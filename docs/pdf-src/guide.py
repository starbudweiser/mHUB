"""mHUB, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User Guide"), "cover-interface.jpg")
d.version, d.date = "1.3.7", ["30 décembre 2026", "December 30, 2026"]
d.cover(("Installer mHUB, puis installer, mettre à jour, ouvrir et régler les applis du kit.",
         "Set up mHUB, then install, update, open and configure the toolkit apps."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Premiers pas", "Getting started"),
         ("Ce qu'il faut, comment installer mHUB et ce qui se passe au premier lancement.",
          "What you need, how to install mHUB and what happens at first launch."),
         "why.jpg", ("Premiers pas", "Getting started"))

d.add(title(("Premiers pas", "Getting started"), ("Installer mHUB", "Install mHUB")) +
      table((["Il faut", "Détail"], ["You need", "Detail"]),
            [(["Un Mac", "Apple Silicon, macOS 15 ou plus"], ["A Mac", "Apple Silicon, macOS 15 or later"]),
             (["Une connexion", "Pour lire le catalogue et télécharger les applis"], ["A connection", "To read the catalog and download apps"])]) +
      steps([("Téléchargez l'archive de la dernière release sur <b>github.com/starbudweiser/mHUB</b>.",
              "Download the archive of the latest release from <b>github.com/starbudweiser/mHUB</b>."),
             ("Décompressez-la, placez <b>mHUB.app</b> dans le dossier de votre choix et ouvrez-la.",
              "Unzip it, put <b>mHUB.app</b> in the folder you like and open it."),
             ("Au premier lancement, la fenêtre s'ouvre. Ensuite, mHUB reste dans la barre des menus : l'icône jaune permet de la rouvrir.",
              "At first launch the window opens. After that mHUB lives in the menu bar: the yellow icon brings it back.")]) +
      note(("Les applis déjà installées sont reconnues toutes seules, dans le dossier d'installation, dans Applications ou dans ~/Applications.",
            "Apps you already have are recognized automatically, in the install folder, in Applications or in ~/Applications.")) +
      note(("Dans la version publiée, l'installation automatique des mises à jour est <b>activée</b> au départ. Elle se coupe dans les réglages.",
            "In the released version, automatic installation of updates is <b>on</b> to begin with. You can turn it off in Settings.")),
      ("Premiers pas", "Getting started"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("La fenêtre", "The window"),
         ("La bibliothèque, la recherche et la fiche de chaque appli.",
          "The library, the search field and the panel for each app."),
         "window.jpg", ("Fenêtre", "Window"), right=True)

d.add(title(("Fenêtre", "Window"), ("Se repérer", "Finding your way")) +
      shot_marked("catalogue", [(12.5, 9.9), (72, 5.8), (29, 10.6), (97, 7.2), (81.5, 2), (12, 96.8)],
            [("À gauche, filtrez : Toutes, Installées, Mises à jour, Non installées, ou une des huit catégories.", "On the left, filter: All, Installed, Updates, Not installed, or one of the eight categories."),
             ("Tapez un nom ou un mot de la description. Le bouton voisin trie par nom ou par état.", "Type a name or a word from the description. The button next to it sorts by name or status."),
             ("Cliquez sur une carte pour afficher sa fiche.", "Click a card to show its details."),
             ("La fiche : versions, taille, dossier, aperçu et boutons.", "The panel: versions, size, folder, preview and buttons."),
             ("« Vérifier » relance la recherche de mises à jour. La roue dentée ouvre les réglages.", "“Check” looks for updates again. The gear opens Settings."),
             ("Résumé des mises à jour et bouton « Tout mettre à jour ».", "Update summary and the “Update all” button.")]),
      ("Fenêtre", "Window"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Installer et mettre à jour", "Install and update"),
         ("Ce que fait chaque bouton, et ce que mHUB vérifie avant de copier une appli.",
          "What each button does, and what mHUB checks before copying an app."),
         "how.jpg", ("Applis", "Apps"))

d.add(title(("Applis", "Apps"), ("Les boutons", "The buttons")) +
      table((["État", "Boutons"], ["Status", "Buttons"]),
            [(["Non installée", "Installer"], ["Not installed", "Install"]),
             (["Mise à jour", "Ouvrir, Mettre à jour"], ["Update", "Open, Update"]),
             (["À jour ou Installée", "Ouvrir, Réglages"], ["Up to date or Installed", "Open, Settings"]),
             (["Pas encore publique", "Aucun"], ["Not public yet", "None"])]) +
      h3(("Ce qui se passe à l'installation", "What happens during an install")) +
      steps([("Téléchargement de la dernière release publique.", "The latest public release is downloaded."),
             ("Vérification de la signature Developer ID, de l'équipe et de l'identifiant. Si elle échoue, rien n'est installé.", "The Developer ID signature, team and identifier are checked. If that fails, nothing is installed."),
             ("Copie dans le dossier d'installation. Une mise à jour remplace l'appli là où elle se trouve.", "The app is copied to the install folder. An update replaces it where it already is.")]) +
      note(("<b>Attention.</b> « Mettre à jour » et « Tout mettre à jour » quittent les applis ouvertes, les mettent à jour et les relancent. Enregistrez votre travail avant. L'installation automatique, elle, laisse les applis ouvertes tranquilles.",
            "<b>Careful.</b> “Update” and “Update all” quit open apps, update them and relaunch them. Save your work first. Automatic installation leaves open apps alone.")),
      ("Applis", "Apps"))

d.add(title(("Applis", "Apps"), ("Ouvrir, régler, quitter", "Open, configure, quit")) +
      h3(("Réglages d'une appli", "An app's settings")) +
      text("« Réglages » ouvre les réglages de l'appli choisie. Selon l'appli, mHUB passe par une adresse dédiée ou actionne son menu « Réglages… », en la lançant au besoin. La seconde méthode demande une autorisation.",
           "“Settings” opens the settings of the selected app. Depending on the app, mHUB uses a dedicated address or triggers its “Settings…” menu item, launching the app if needed. The second method needs a permission.") +
      note(("mHUB affiche les étapes à suivre dans Réglages Système (avant macOS 27.3 : Confidentialité et sécurité > Accessibilité). Cliquez ensuite de nouveau sur « Réglages ».",
            "mHUB shows the steps to follow in System Settings (before macOS 27.3: Privacy & Security > Accessibility). Then click “Settings” again.")) +
      h3(("Dans la fiche", "In the details panel")) +
      bullets([("<b>Quitter</b> apparaît quand l'appli tourne.", "<b>Quit</b> appears while the app is running."),
               ("<b>Afficher dans le Finder</b> montre où elle est rangée.", "<b>Show in Finder</b> reveals where it is stored."),
               ("<b>Sombre / Clair</b> change l'aperçu quand les deux existent.", "<b>Dark / Light</b> switches the preview when both exist.")]) +
      h3(("Activité", "Activity")) +
      text("Pendant une installation, une entrée « Activité » apparaît à gauche avec l'avancement. En cas d'échec : « Réessayer » ou « Fermer ».",
           "While something is installing, an “Activity” entry appears on the left with its progress. If it fails: “Retry” or “Close”."),
      ("Applis", "Apps"))

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("La barre des menus", "The menu bar"),
         ("L'icône jaune donne accès aux applis sans ouvrir la fenêtre.",
          "The yellow icon reaches your apps without opening the window."),
         "menu.jpg", ("Menu", "Menu"), right=True)

d.add(title(("Menu", "Menu"), ("Le menu de mHUB", "The mHUB menu")) +
      table((["Élément", "Rôle"], ["Item", "What it does"]),
            [(["Pastille rouge", "Au moins une mise à jour est disponible"], ["Red dot", "At least one update is available"]),
             (["En-tête", "Nombre d'applis installées et de mises à jour"], ["Header", "Number of installed apps and of updates"]),
             (["Une ligne par appli", "Les dix premières, puis « Autres applis ». Le signe ⟳ marque une mise à jour"], ["One line per app", "The first ten, then “Other apps”. A ⟳ sign marks an update"]),
             (["Tout mettre à jour", "Visible s'il y a des mises à jour"], ["Update all", "Shown when there are updates"]),
             (["Ouvrir le catalogue…", "Affiche la fenêtre"], ["Open the catalog…", "Shows the window"]),
             (["Réglages de mHUB…", "Ouvre les réglages"], ["mHUB Settings…", "Opens Settings"]),
             (["À propos, Quitter", "Version et licence ; ferme mHUB"], ["About, Quit", "Version and license; closes mHUB"])]) +
      h3(("Le sous-menu d'une appli", "An app's submenu")) +
      bullets([("Version installée et état.", "Installed version and status."),
               ("Ouvrir et Réglages…", "Open and Settings…"),
               ("Mettre à jour, quand une version plus récente existe.", "Update, when a newer version exists."),
               ("Quitter, quand l'appli tourne.", "Quit, while the app is running.")]),
      ("Menu", "Menu"))

# 5 -------------------------------------------------------------------------------------------------------------------------------
d.opener("5", ("Les réglages", "Settings"),
         ("Présence, mises à jour, dossier d'installation et ouverture de session.",
          "Presence, updates, install folder and opening at login."),
         "settings.jpg", ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Une ligne par réglage", "One row per setting")) +
      shot_side("reglages",
                "<ol class='legend'><li><b>Présence</b> : Dock, barre des menus (par défaut) ou les deux.</li><li><b>Installation automatique</b> : jamais pendant qu'une appli est ouverte.</li><li><b>Vérification</b> : une fois par jour, ou à la demande.</li><li><b>Dossier d'installation</b> : par défaut ~/Applications/Applications Personnelles.</li><li><b>Ouvrir à la session</b> : sans afficher de fenêtre.</li><li><b>Mise à jour de mHUB</b> : « Rechercher », puis « Installer ».</li><li><b>Soutenir</b> : facultatif.</li><li><b>À propos</b> : version et licence.</li></ol>",
                "<ol class='legend'><li><b>Presence</b>: Dock, menu bar (default) or both.</li><li><b>Automatic install</b>: never while an app is open.</li><li><b>Checks</b>: once a day, or on demand.</li><li><b>Install folder</b>: ~/Applications/Applications Personnelles by default.</li><li><b>Open at login</b>: no window shown.</li><li><b>mHUB update</b>: “Check”, then “Install”.</li><li><b>Support</b>: optional.</li><li><b>About</b>: version and license.</li></ol>",
                width="70mm") +
      note(("mHUB suit la langue du système (français, anglais, espagnol, italien, sinon anglais) et son thème : sombre, ou sable en mode clair.",
            "mHUB follows the system language (French, English, Spanish, Italian, otherwise English) and theme: dark, or sand in light mode.")),
      ("Réglages", "Settings"))

# 6 -------------------------------------------------------------------------------------------------------------------------------
d.chapter("6", ("Dépannage et licence", "Troubleshooting and license"))
d.add(title(("Dépannage", "Troubleshooting"), ("En cas de souci", "When something goes wrong")) +
      table((["Message ou symptôme", "Que faire"], ["Message or symptom", "What to do"]),
            [(["Réseau indisponible, Téléchargement impossible", "Vérifiez la connexion, puis « Réessayer »"], ["Network unavailable, Download failed", "Check the connection, then “Retry”"]),
             (["Signature invalide : installation refusée", "N'installez pas cette archive à la main ; signalez-le sur GitHub"], ["Invalid signature: installation refused", "Do not install that archive by hand; report it on GitHub"]),
             (["Impossible d'écrire dans le dossier d'installation", "Choisissez un autre dossier dans les réglages"], ["Cannot write to the install folder", "Pick another folder in Settings"]),
             (["La date de « Vérifié » ne change pas", "Des dépôts n'ont pas répondu (réseau ou GitHub indisponible) : réessayez plus tard"], ["The “Checked” time does not move", "Some repositories did not answer (network or GitHub unavailable): try again later"]),
             (["En attente de la fermeture de l'appli", "Fermez l'appli ou enregistrez ce qu'elle demande, puis « Quitter et mettre à jour »"], ["Waiting for the app to quit", "Close the app or answer its save prompt, then “Quit and update”"])]) +
      identity("mHUB fait partie du DESKTOP MAC TOOLKIT.", "mHUB is part of the DESKTOP MAC TOOLKIT.") +
      text("Licence MIT, fourni en l'état et sans garantie. Code : <b>github.com/starbudweiser/mHUB</b>. Soutien facultatif : github.com/sponsors/starbudweiser.",
           "MIT license, provided as is, without warranty. Code: <b>github.com/starbudweiser/mHUB</b>. Optional support: github.com/sponsors/starbudweiser."),
      ("Dépannage", "Troubleshooting"))
