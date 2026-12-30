// mHUB — état central : catalogue, applis installées, versions disponibles, installations et mises à jour.
import AppKit
import ServiceManagement

enum AppStatus: Equatable {
    case notInstalled, unavailable, upToDate, update(String), noRepo
}

enum TaskState: Equatable {
    case preparing, downloading(Double), verifying, installing, waitQuit
    case failed(String), done(String)
}

struct InstalledApp { let url: URL; let version: String }

enum Prefs {
    static let d = UserDefaults.standard
    /// Édition de test (fr.stephan.mhub.test) : données à part, dossier d'installation isolé, ne voit que ses propres applis.
    static let isTest = Bundle.main.bundleIdentifier?.hasSuffix(".test") ?? false
    static var autoInstall: Bool {
        get { d.object(forKey: "autoInstall") as? Bool ?? !((Bundle.main.bundleIdentifier?.hasSuffix(".dev") ?? false) || isTest) }
        set { d.set(newValue, forKey: "autoInstall") }
    }
    static var dailyCheck: Bool {
        get { d.object(forKey: "dailyCheck") as? Bool ?? true }
        set { d.set(newValue, forKey: "dailyCheck") }
    }
    static var lastCheck: Date? {
        get { d.object(forKey: "lastCheck") as? Date }
        set { d.set(newValue, forKey: "lastCheck") }
    }
    static var releasesCache: [String: Release] {
        get { (d.data(forKey: "releasesCache")).flatMap { try? JSONDecoder().decode([String: Release].self, from: $0) } ?? [:] }
        set { d.set(try? JSONEncoder().encode(newValue), forKey: "releasesCache") }
    }
    static var installDir: URL {
        get {
            if let p = d.string(forKey: "installDir") { return URL(fileURLWithPath: p) }
            if isTest {
                let u = FileManager.default.homeDirectoryForCurrentUser.appendingPathComponent("Library/Application Support/mHUB Test/Applications")
                try? FileManager.default.createDirectory(at: u, withIntermediateDirectories: true)
                return u
            }
            return FileManager.default.homeDirectoryForCurrentUser.appendingPathComponent("Applications/Applications Personnelles")
        }
        set { d.set(newValue.path, forKey: "installDir") }
    }
}

@MainActor
final class Store: ObservableObject {
    static let shared = Store()

    @Published private(set) var catalog = Catalog.load()
    @Published private(set) var installed: [String: InstalledApp] = [:]
    @Published private(set) var releases: [String: Release] = Prefs.releasesCache
    @Published private(set) var tasks: [String: TaskState] = [:]
    @Published private(set) var checking = false
    @Published private(set) var lastCheck: Date? = Prefs.lastCheck
    @Published private(set) var running: Set<String> = []

    private struct Pending { let app: URL; let work: URL; let notarized: Bool }
    private var pending: [String: Pending] = [:]
    private var timer: Timer?

    var apps: [CatalogApp] { catalog.apps }

    // MARK: Démarrage

    func start() {
        Prefs.d.removeObject(forKey: "releaseEtags")   // laissé par les versions jusqu'à 1.3.6
        scan()
        NSWorkspace.shared.notificationCenter.addObserver(forName: NSWorkspace.didLaunchApplicationNotification, object: nil, queue: .main) { _ in Task { @MainActor in Store.shared.refreshRunning(); Store.shared.scan() } }
        NSWorkspace.shared.notificationCenter.addObserver(forName: NSWorkspace.didTerminateApplicationNotification, object: nil, queue: .main) { _ in Task { @MainActor in Store.shared.refreshRunning(); Store.shared.scan() } }
        // Une appli qui se met à jour elle-même change sur le disque sans que mHUB le sache : on relit à chaque retour au premier plan.
        NotificationCenter.default.addObserver(forName: NSApplication.didBecomeActiveNotification, object: nil, queue: .main) { _ in Task { @MainActor in Store.shared.scan() } }
        refreshRunning()
        timer = Timer.scheduledTimer(withTimeInterval: 1800, repeats: true) { _ in Task { @MainActor in Store.shared.tick() } }
        tick()
    }

    /// Une vérification par jour (sauf mode manuel), puis installation automatique des mises à jour.
    func tick() {
        if Prefs.dailyCheck, Date().timeIntervalSince(lastCheck ?? .distantPast) > 24 * 3600 { Task { await checkAll() } }
        installPendingAutomatically()
    }

    // MARK: Applis installées

    private var searchDirs: [URL] {
        let home = FileManager.default.homeDirectoryForCurrentUser
        if Prefs.isTest { return [Prefs.installDir] }
        return [Prefs.installDir, home.appendingPathComponent("Applications/Applications Personnelles"),
                home.appendingPathComponent("Applications"), URL(fileURLWithPath: "/Applications")]
    }

    func scan() {
        var found: [String: InstalledApp] = [:]
        let wanted = Set(apps.map(\.bundleId))
        for dir in searchDirs {
            let items = (try? FileManager.default.contentsOfDirectory(at: dir, includingPropertiesForKeys: nil)) ?? []
            for u in items where u.pathExtension == "app" {
                // Lecture directe de l'Info.plist : Bundle(url:) garde en mémoire la version lue la première fois.
                guard let info = NSDictionary(contentsOf: u.appendingPathComponent("Contents/Info.plist")),
                      let id = info["CFBundleIdentifier"] as? String, wanted.contains(id), found[id] == nil else { continue }
                found[id] = InstalledApp(url: u, version: info["CFBundleShortVersionString"] as? String ?? "?")
            }
        }
        installed = found
    }

    func refreshRunning() {
        running = Set(apps.filter { !NSRunningApplication.runningApplications(withBundleIdentifier: $0.bundleId).isEmpty }.map(\.bundleId))
    }

    func isRunning(_ a: CatalogApp) -> Bool { running.contains(a.bundleId) }

    func status(_ a: CatalogApp) -> AppStatus {
        if let i = installed[a.bundleId] {
            if let r = releases[a.id], VersionCompare.isNewer(r.version, than: i.version) { return .update(r.version) }
            return a.repo == nil ? .noRepo : .upToDate
        }
        return a.repo == nil ? .unavailable : .notInstalled
    }

    var installedApps: [CatalogApp] { apps.filter { installed[$0.bundleId] != nil } }
    var updatable: [CatalogApp] { apps.filter { if case .update = status($0) { return true }; return false } }
    var activeTasks: [CatalogApp] { apps.filter { tasks[$0.id] != nil } }

    // MARK: Vérification des versions

    func checkAll() async {
        guard !checking else { return }
        checking = true
        defer { checking = false }
        scan()
        if let c = await Catalog.fetchNewer(than: catalog) { catalog = c }
        // L'index ne sert qu'aux applis encore inconnues (premier lancement, ajouts au catalogue).
        let index = apps.contains { $0.repo != nil && releases[$0.id] == nil } ? await Release.index(owner: catalog.owner) : [:]
        var failures = 0
        let owner = catalog.owner
        var todo = apps.compactMap { a in a.repo.map { (id: a.id, repo: $0, known: [releases[a.id], index[a.id]].compactMap { $0 }) } }[...]
        await withTaskGroup(of: (String, Result<Release?, Error>).self) { group in
            func next() {
                guard let a = todo.popFirst() else { return }
                group.addTask {
                    do { return (a.id, .success(try await Release.latest(owner: owner, repo: a.repo, known: a.known))) }
                    catch { return (a.id, .failure(error)) }
                }
            }
            for _ in 0..<8 { next() }
            for await (id, r) in group {
                switch r {
                case .success(let rel): if let rel, releases[id] != rel { releases[id] = rel }
                case .failure: failures += 1
                }
                next()
            }
        }
        // Si des dépôts n'ont pas répondu (limite de GitHub, réseau), on ne prétend pas avoir tout vérifié.
        if failures == 0 { lastCheck = Date(); Prefs.lastCheck = lastCheck }
        Prefs.releasesCache = releases
        installPendingAutomatically()
    }

    private func installPendingAutomatically() {
        guard Prefs.autoInstall else { return }
        for a in updatable where tasks[a.id] == nil && !isRunning(a) { install(a) }
    }

    // MARK: Installation et mise à jour

    func install(_ a: CatalogApp) {
        if let t = tasks[a.id], !isFailed(t) { return }
        Task { await perform(a) }
    }

    func updateAll() { for a in updatable { install(a) } }

    private func isFailed(_ t: TaskState) -> Bool { if case .failed = t { return true }; return false }

    private func perform(_ a: CatalogApp) async {
        guard let repo = a.repo else { return }
        tasks[a.id] = .preparing
        do {
            var rel: Release
            if let r = releases[a.id] { rel = r } else { rel = try await Release.fetch(owner: catalog.owner, repo: repo) }
            releases[a.id] = rel
            tasks[a.id] = .downloading(0)
            let id = a.id
            let onProgress: @Sendable (Double) -> Void = { p in Task { @MainActor in Store.shared.progress(id, p) } }
            let zip: URL
            do { zip = try await Net.download(rel.asset, progress: onProgress) } catch HubError.download {
                // Fichier remplacé dans une release déjà connue : on relit son adresse, une fois.
                let fresh = try await Release.fetch(owner: catalog.owner, repo: repo)
                guard fresh.asset != rel.asset else { throw HubError.download }
                rel = fresh; releases[a.id] = fresh
                zip = try await Net.download(rel.asset, progress: onProgress)
            }
            defer { try? FileManager.default.removeItem(at: zip) }
            tasks[a.id] = .verifying
            let work = FileManager.default.temporaryDirectory.appendingPathComponent("mhub-\(UUID().uuidString)")
            try FileManager.default.createDirectory(at: work, withIntermediateDirectories: true)
            let app = try await Verify.extract(zip: zip, into: work, preferring: a.name)
            let notarized: Bool
            do { notarized = try await Verify.app(app, bundleId: a.bundleId, teamID: catalog.teamID) }
            catch { try? FileManager.default.removeItem(at: work); throw error }
            pending[a.id] = Pending(app: app, work: work, notarized: notarized)
            // Clic explicite sur « Mettre à jour » : l'appli ouverte est quittée poliment puis relancée (jamais en automatique : cf. installPendingAutomatically).
            if isRunning(a) { quitAndUpdate(a); return }
            try await swap(a, relaunch: false)
        } catch {
            tasks[a.id] = .failed(error.localizedDescription)
        }
    }

    private func progress(_ id: String, _ p: Double) {
        if case .downloading = tasks[id] { tasks[id] = .downloading(p) }
    }

    /// Quitte l'appli ouverte, installe la nouvelle version, puis la relance sans prendre le focus.
    func quitAndUpdate(_ a: CatalogApp) {
        Task {
            guard pending[a.id] != nil else { return }
            tasks[a.id] = .installing
            NSRunningApplication.runningApplications(withBundleIdentifier: a.bundleId).forEach { $0.terminate() }
            for _ in 0..<50 where isRunningNow(a) { try? await Task.sleep(nanoseconds: 300_000_000) }
            if isRunningNow(a) { tasks[a.id] = .waitQuit; return }
            do { try await swap(a, relaunch: true) } catch { tasks[a.id] = .failed(error.localizedDescription) }
        }
    }

    private func isRunningNow(_ a: CatalogApp) -> Bool { !NSRunningApplication.runningApplications(withBundleIdentifier: a.bundleId).isEmpty }

    private func swap(_ a: CatalogApp, relaunch: Bool) async throws {
        guard let p = pending[a.id] else { return }
        tasks[a.id] = .installing
        let fm = FileManager.default
        let dest = installed[a.bundleId]?.url ?? Prefs.installDir.appendingPathComponent(p.app.lastPathComponent)
        do {
            try fm.createDirectory(at: dest.deletingLastPathComponent(), withIntermediateDirectories: true)
            if fm.fileExists(atPath: dest.path) { try fm.removeItem(at: dest) }
        } catch { throw HubError.write }
        let c = await Sh.run("/usr/bin/ditto", [p.app.path, dest.path])
        guard c.code == 0 else { throw HubError.write }
        _ = await Sh.run("/usr/bin/xattr", ["-dr", "com.apple.quarantine", dest.path])
        try? fm.removeItem(at: p.work)
        pending[a.id] = nil
        scan()
        tasks[a.id] = .done(L.t(p.notarized ? "task.signedNotarized" : "task.signed"))
        if relaunch {
            let cfg = NSWorkspace.OpenConfiguration(); cfg.activates = false
            NSWorkspace.shared.openApplication(at: dest, configuration: cfg) { _, _ in }
        }
        let id = a.id
        DispatchQueue.main.asyncAfter(deadline: .now() + 10) { Task { @MainActor in
            if case .done = Store.shared.tasks[id] { Store.shared.tasks[id] = nil }
        } }
    }

    func dismiss(_ a: CatalogApp) {
        if let p = pending[a.id] { try? FileManager.default.removeItem(at: p.work); pending[a.id] = nil }
        tasks[a.id] = nil
    }

    // MARK: Lancement

    func open(_ a: CatalogApp) {
        guard let i = installed[a.bundleId] else { return }
        NSWorkspace.shared.openApplication(at: i.url, configuration: NSWorkspace.OpenConfiguration()) { _, _ in }
    }

    func quit(_ a: CatalogApp) {
        NSRunningApplication.runningApplications(withBundleIdentifier: a.bundleId).forEach { $0.terminate() }
    }

    func reveal(_ a: CatalogApp) {
        if let i = installed[a.bundleId] { NSWorkspace.shared.activateFileViewerSelecting([i.url]) }
    }

    func canOpenSettings(_ a: CatalogApp) -> Bool { installed[a.bundleId] != nil }

    /// Réglages d'une appli : schéma d'URL déclaré, sinon élément de menu « Réglages… » actionné par l'accessibilité.
    func openSettings(_ a: CatalogApp) {
        guard let i = installed[a.bundleId] else { return }
        if let u = a.settings?.url, let url = URL(string: u) { NSWorkspace.shared.open(url); return }
        let running = NSRunningApplication.runningApplications(withBundleIdentifier: a.bundleId).first
        let args = a.settings?.args
        Task { await AppSettings.open(app: running, launching: i.url, args: args) }
    }

    // MARK: Présence des applis (icône de la barre des menus)

    func menuBarIconOn(_ a: CatalogApp) -> Bool { Prefs.d.object(forKey: "presence." + a.bundleId) as? Bool ?? true }

    func setMenuBarIcon(_ a: CatalogApp, _ on: Bool) {
        Prefs.d.set(on, forKey: "presence." + a.bundleId)
        DistributedNotificationCenter.default().postNotificationName(Notification.Name("fr.stephan.toolkit.presence"), object: nil,
            userInfo: ["app": a.bundleId, "visible": on], deliverImmediately: true)
        objectWillChange.send()
    }

    // MARK: Ouverture de session

    var launchAtLogin: Bool { SMAppService.mainApp.status == .enabled }
    func setLaunchAtLogin(_ on: Bool) {
        do { if on { try SMAppService.mainApp.register() } else { try SMAppService.mainApp.unregister() } } catch {}
        objectWillChange.send()
    }

    func setInstallDir(_ u: URL) { Prefs.installDir = u; scan(); objectWillChange.send() }
}
