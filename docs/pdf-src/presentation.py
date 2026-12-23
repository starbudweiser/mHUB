"""mHUB, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Installer, mettre à jour et lancer les applis du DESKTOP MAC TOOLKIT depuis une seule icône.",
         "Install, update and launch the DESKTOP MAC TOOLKIT apps from a single icon."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Pourquoi un hub", "Why a hub"),
         ("Le kit compte des dizaines d'applis. mHUB les range au même endroit et les tient à jour.",
          "The toolkit has dozens of apps. mHUB keeps them in one place and up to date."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Quatre raisons de l'utiliser", "Four reasons to use it")) +
      cards([("Une icône pour tout", "Une icône jaune dans la barre des menus ouvre toutes les applis installées, chacune avec son sous-menu : ouvrir, réglages, icône de barre des menus.",
              "One icon for everything", "A yellow icon in the menu bar opens every installed app, each with its own submenu: open, settings, menu bar icon."),
             ("Le kit au même endroit", "Les applis du kit, décrites en une phrase, rangées en huit catégories, avec recherche et tri. L'installation se fait en un clic, sans passer par GitHub.",
              "The whole toolkit in one place", "The toolkit apps, each described in one sentence, sorted into eight categories, with search and sorting. Installing takes one click, with no trip to GitHub."),
             ("Mises à jour centralisées", "Une vérification par jour, installation automatique en option. Une appli ouverte n'est jamais remplacée sans votre accord.",
              "Centralized updates", "One check per day, optional automatic install. An open app is never replaced without your go-ahead."),
             ("Intégré à macOS", "Les applis vont dans le dossier choisi dans les réglages, leur signature Developer ID est vérifiée, mHUB peut s'ouvrir à la session et parle français, anglais, espagnol et italien.",
              "Built into macOS", "Apps go into the folder you choose in Settings, their Developer ID signature is checked, mHUB can open at login and speaks French, English, Spanish and Italian.")]),
      ("Présentation", "Overview"))

d.add(title(("Fenêtre", "Window"), ("La bibliothèque d'un coup d'œil", "The library at a glance")) +
      shot("catalogue", ("Chaque carte donne l'état de l'appli et l'action utile. Le volet de droite détaille l'appli choisie.",
                         "Each card shows the app's status and the useful action. The panel on the right gives the details of the selected app.")),
      ("Présentation", "Overview"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Comment ça marche", "How it works"),
         ("Un catalogue, une installation vérifiée, des mises à jour sans surprise.",
          "A catalog, a checked install, updates without surprises."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("Quatre étapes", "Four steps")) +
      steps([("<b>Un catalogue.</b> Les applis du kit avec description, catégorie et dépôt. mHUB le lit sur GitHub et garde une copie embarquée en secours, si bien que les nouvelles applis arrivent sans nouvelle version de mHUB.",
              "<b>A catalog.</b> The toolkit apps with description, category and repository. mHUB reads it from GitHub and keeps a bundled copy as a fallback, so new apps arrive without a new version of mHUB."),
             ("<b>Installer.</b> Télécharge la dernière release publique, vérifie la signature Developer ID (même équipe, bon identifiant), indique si l'appli est notarisée, puis l'installe.",
              "<b>Install.</b> Downloads the latest public release, checks the Developer ID signature (same team, right identifier), reports whether the app is notarized, then installs it."),
             ("<b>Mettre à jour.</b> Compare les versions chaque jour. Si l'appli est ouverte, « Quitter et mettre à jour » l'arrête, installe la nouvelle version et la relance.",
              "<b>Update.</b> Compares versions every day. If the app is open, “Quit and update” stops it, installs the new version and relaunches it."),
             ("<b>Lancer et régler.</b> Ouvre l'appli, ouvre ses réglages quand elle le permet, coupe ou remet son icône de barre des menus.",
              "<b>Launch and configure.</b> Opens the app, opens its settings when it offers them, switches its menu bar icon on or off.")]) +
      note(("Les vérifications de version utilisent des requêtes conditionnelles : quand rien n'a changé, GitHub répond « inchangé » sans entamer sa limite horaire.",
            "Version checks use conditional requests: when nothing has changed, GitHub answers “unchanged” without using up its hourly limit.")),
      ("Fonctionnement", "How it works"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("En bref", "At a glance"),
         ("Les données utiles, et ce que mHUB laisse volontairement aux applis.",
          "The key facts, and what mHUB deliberately leaves to the apps."),
         "brief.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique et limites", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.3.5 · licence MIT"], ["Version", "1.3.5 · MIT license"]),
             (["Système", "macOS 15 ou plus · Apple Silicon"], ["System", "macOS 15 or later · Apple Silicon"]),
             (["Langues", "français, anglais, espagnol, italien (selon le système)"], ["Languages", "French, English, Spanish, Italian (follows the system)"]),
             (["Présence", "barre des menus (par défaut), Dock ou les deux"], ["Presence", "menu bar (default), Dock or both"]),
             (["Apparence", "sombre ou sable, selon le thème du système"], ["Appearance", "dark or sand, following the system theme"])]) +
      h3(("Ce que mHUB ne fait pas", "What mHUB does not do")) +
      bullets([("Il n'héberge pas les interfaces des applis : chacune reste une appli à part entière.", "It does not host the apps' interfaces: each one stays a full app of its own."),
               ("Il n'a pas de panneau de réglages commun : « Réglages » ouvre ceux de l'appli.", "It has no shared settings panel: “Settings” opens the app's own."),
               ("Une appli sans release publique s'affiche « Pas encore publique » (ou « Installée » si elle est déjà là).", "An app without a public release shows “Not public yet” (or “Installed” if it is already there)."),
               ("« Réglages » et l'icône de barre des menus supposent que l'appli les propose.", "“Settings” and the menu bar icon switch need the app to support them.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mHUB fait partie du DESKTOP MAC TOOLKIT.", "mHUB is part of the DESKTOP MAC TOOLKIT.") +
      text(["mHUB est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code est sur <b>github.com/starbudweiser/mHUB</b>."],
           ["mHUB is published under the <b>MIT license</b>, as is and without warranty. The code is at <b>github.com/starbudweiser/mHUB</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, aucune fonction bloquée. Lien en bas de la fenêtre « À propos » : github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no feature locked. Link at the bottom of the “About” window: github.com/sponsors/starbudweiser.")) +
      stats([("42", ("applis au catalogue", "apps in the catalog")), ("8", ("catégories", "categories")), ("4", ("langues", "languages")), ("1.3.5", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
