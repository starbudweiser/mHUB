"""mHUB, document « Interface » (FR | EN)."""
from socle_pdf import *

d = Doc("interface", ("Interface", "Interface"), "cover-interface.jpg")
d.cover(("La fenêtre, le menu de la barre des menus et les réglages de mHUB, repérés un par un.",
         "The window, the menu bar menu and the settings of mHUB, marked one by one."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("La fenêtre", "The window"),
         ("La bibliothèque des applis, leur état et le détail de l'appli choisie.",
          "The app library, their status and the details of the selected app."),
         "window.jpg", ("Fenêtre", "Window"))

d.add(title(("Fenêtre", "Window"), ("La bibliothèque", "The library")) +
      shot_marked("catalogue", [(12.5, 9.9), (72, 5.8), (29, 10.6), (97, 7.2), (84, 2), (12, 96.8)],
            [("Bibliothèque : Toutes, Installées, Mises à jour, Non installées, puis les catégories.", "Library: All, Installed, Updates, Not installed, then the categories."),
             ("Recherche par nom et tri par nom ou par état.", "Search by name, sorting by name or by status."),
             ("Chaque carte donne l'icône, l'état, la description et l'action utile : Installer, Mettre à jour, Ouvrir ou Réglages.", "Each card shows the icon, status, description and the useful action: Install, Update, Open or Settings."),
             ("Le volet de droite détaille l'appli choisie.", "The panel on the right gives the details of the selected app."),
             ("Heure de la dernière vérification, bouton Vérifier et accès aux réglages dans le bandeau du haut.", "Time of the last check, the Check button and a shortcut to the settings in the top band."),
             ("« Tout mettre à jour » apparaît ici dès qu'une mise à jour existe.", "“Update all” appears here as soon as an update exists.")]),
      ("Fenêtre", "Window"))

d.add(title(("Détail", "Details"), ("États d'une carte et fiche d'appli", "Card states and app panel")) +
      table((["État de la carte", "Ce que mHUB propose"], ["Card status", "What mHUB offers"]),
            [(["Non installée", "Installer"], ["Not installed", "Install"]),
             (["Mise à jour disponible", "Mettre à jour, ou Quitter et mettre à jour si l'appli est ouverte"], ["Update available", "Update, or Quit and update if the app is open"]),
             (["À jour", "Ouvrir et Réglages"], ["Up to date", "Open and Settings"]),
             (["Pas encore publique", "Rien à installer pour l'instant"], ["Not public yet", "Nothing to install for now"]),
             (["Installée", "L'appli est présente, sans release publique à suivre"], ["Installed", "The app is present, with no public release to follow"])]) +
      h3(("La fiche", "The panel")) +
      bullets([("Catégorie, version installée, dernière version, taille et dossier.", "Category, installed version, latest version, size and folder."),
               ("Un aperçu de l'appli, en sombre ou en clair d'un clic.", "A preview of the app, dark or light with one click."),
               ("Afficher dans le Finder, Ouvrir et Réglages.", "Show in Finder, Open and Settings.")]) +
      text("La fenêtre suit le thème du système : sombre, ou sable en mode clair. Le « m » du nom prend la couleur du logo.",
           "The window follows the system theme: dark, or sand in light mode. The “m” of the name takes the logo color."),
      ("Fenêtre", "Window"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Le menu de la barre des menus", "The menu bar menu"),
         ("Une seule icône pour ouvrir, régler et mettre à jour sans ouvrir la fenêtre.",
          "A single icon to open, configure and update without opening the window."),
         "menu.jpg", ("Menu", "Menu"), right=True)

d.add(title(("Menu", "Menu"), ("Ce que contient le menu", "What the menu holds")) +
      steps([("<b>L'icône.</b> Un cœur et six satellites en jaune ; une pastille rouge signale des mises à jour.",
              "<b>The icon.</b> A yellow hub with six satellites; a red dot flags available updates."),
             ("<b>L'en-tête.</b> Le nombre d'applis installées et de mises à jour disponibles.",
              "<b>The header.</b> The number of installed apps and of available updates."),
             ("<b>Une ligne par appli installée.</b> Les dix premières sont dans le menu, les autres sous « Autres applis ».",
              "<b>One line per installed app.</b> The first ten are in the menu, the rest sit under “Other apps”."),
             ("<b>Le bas du menu.</b> Tout mettre à jour (s'il y a des mises à jour), ouvrir le catalogue, réglages de mHUB, à propos, quitter.",
              "<b>The bottom of the menu.</b> Update all (when there are updates), open the catalog, mHUB settings, about, quit.")]) +
      h3(("Le sous-menu d'une appli", "An app's submenu")) +
      bullets([("Version installée et état.", "Installed version and status."),
               ("Ouvrir, et Réglages… quand l'appli les propose.", "Open, and Settings… when the app offers them."),
               ("Une case pour afficher ou masquer l'icône de l'appli dans la barre des menus.", "A switch to show or hide the app's own menu bar icon."),
               ("Mettre à jour vers la nouvelle version, ou Quitter l'appli si elle tourne.", "Update to the new version, or Quit the app when it is running.")]),
      ("Menu", "Menu"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Les réglages", "Settings"),
         ("Une petite fenêtre, une ligne par réglage.",
          "A small window, one row per setting."),
         "settings.jpg", ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Une ligne par réglage", "One row per setting")) +
      shot_side("reglages",
                "<ol class='legend'><li>Présence : Dock, barre des menus ou les deux.</li><li>Installation automatique des mises à jour, jamais pendant qu'une appli est ouverte.</li><li>Vérification quotidienne ou manuelle.</li><li>Dossier d'installation, par défaut « Applications Personnelles ».</li><li>Ouverture de mHUB à la session.</li><li>Mise à jour de mHUB lui-même.</li><li>Soutien facultatif au projet.</li><li>Version et fenêtre « À propos ».</li></ol>",
                "<ol class='legend'><li>Presence: Dock, menu bar or both.</li><li>Automatic install of updates, never while an app is open.</li><li>Daily or manual checks.</li><li>Install folder, “Applications Personnelles” by default.</li><li>Open mHUB at login.</li><li>Update of mHUB itself.</li><li>Optional support for the project.</li><li>Version and the “About” window.</li></ol>",
                width="70mm"),
      ("Réglages", "Settings"))
