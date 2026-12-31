# mHUB: user guide

Version 1.3.7 · macOS 15 or later (Apple Silicon) · DESKTOP MAC TOOLKIT

mHUB installs, updates, opens and configures the DESKTOP MAC TOOLKIT apps from a single icon. Each app stays an app of its own.

## Installing mHUB

1. Download the archive of the latest release from [github.com/starbudweiser/mHUB](https://github.com/starbudweiser/mHUB/releases).
2. Unzip it, put `mHUB.app` in the folder you like and open it.
3. At first launch the window opens. After that mHUB lives in the menu bar, and the yellow icon brings it back.

Apps already in the install folder, in Applications or in `~/Applications` are recognized automatically. In the released version, automatic installation of updates is on to begin with.

## The window

![The mHUB library](img/catalogue-en.png)

- On the left: All, Installed, Updates, Not installed, then eight categories.
- Above the list: search by name or description, and sorting by name or status.
- On the right: the panel of the selected app, with versions, size, folder, preview (dark or light when both exist) and buttons.
- At the top: time of the last check, the "Check" button and Settings.
- Bottom left: update summary and "Update all".

## Installing and updating apps

| Status | Buttons |
| --- | --- |
| Not installed | Install |
| Update | Open, Update |
| Up to date or Installed | Open, Settings |
| Not public yet | none |

mHUB downloads the latest public release, checks the Developer ID signature, team and identifier, then copies the app. If the check fails, nothing is installed. An update replaces the app where it already is.

**Careful:** "Update" and "Update all" quit open apps, update them and relaunch them. Save your work first. Automatic installation does not touch open apps.

While something is installing, an "Activity" entry appears on the left. If it fails, choose "Retry" or "Close".

## Open, configure, quit

- "Settings" opens the app's settings, through a dedicated address or by triggering its "Settings…" menu item (the app is launched if needed). The second method needs a permission, which you can limit to that app: on macOS 27.3 or later, mHUB shows the steps beside System Settings; on earlier versions, enable mHUB in System Settings > Privacy & Security > Accessibility.
- "Quit" appears in the panel while the app is running.
- "Show in Finder" reveals where it is stored.

## The menu bar

The icon gets a red dot when an update is available. The menu shows the number of installed apps and updates, lists the first ten apps and puts the rest under "Other apps". A ⟳ sign marks an app with an update. Each submenu gives the version, "Open", "Settings…", and when relevant the update or "Quit".

At the bottom: "Update all" (when needed), "Open the catalog…", "mHUB Settings…", "About mHUB" and "Quit mHUB".

## Settings

![mHUB settings](img/reglages-en.png)

| Setting | Effect |
| --- | --- |
| Presence | Dock, menu bar (default) or both |
| Install updates automatically | never while an app is open |
| Update checks | daily or manual |
| Install folder | `~/Applications/Applications Personnelles` by default |
| Open mHUB at login | no window shown |
| mHUB update | "Check", then "Install" |

mHUB follows the system language (French, English, Spanish, Italian, otherwise English) and theme: dark, or sand in light mode.

## Troubleshooting

| Message or symptom | What to do |
| --- | --- |
| Network unavailable, Download failed | check the connection, then "Retry" |
| Invalid signature: installation refused | do not install the archive by hand; report it on GitHub |
| Cannot write to the install folder | pick another folder in Settings |
| The "Checked" time does not move | some repositories did not answer (network or GitHub unavailable); try again later |
| Waiting for the app to quit | close the app or answer its save prompt, then "Quit and update" |

## About

Starbudweiser & Claude Code (Anthropic). MIT License, © 2026 Starbudweiser. Provided as is, without warranty. Optional support: [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
