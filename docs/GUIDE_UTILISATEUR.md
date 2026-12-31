# mHUB : guide utilisateur

Version 1.3.7 · macOS 15 ou plus (Apple Silicon) · DESKTOP MAC TOOLKIT

mHUB installe, met à jour, ouvre et règle les applis du DESKTOP MAC TOOLKIT depuis une seule icône. Chaque appli reste une appli indépendante.

## Installer mHUB

1. Téléchargez l'archive de la dernière release sur [github.com/starbudweiser/mHUB](https://github.com/starbudweiser/mHUB/releases).
2. Décompressez-la, placez `mHUB.app` dans le dossier de votre choix et ouvrez-la.
3. Au premier lancement, la fenêtre s'ouvre. Ensuite, mHUB reste dans la barre des menus et l'icône jaune permet de la rouvrir.

Les applis déjà présentes dans le dossier d'installation, dans Applications ou dans `~/Applications` sont reconnues toutes seules. Dans la version publiée, l'installation automatique des mises à jour est activée au départ.

## La fenêtre

![La bibliothèque de mHUB](img/catalogue-fr.png)

- À gauche : Toutes, Installées, Mises à jour, Non installées, puis huit catégories.
- En haut de la liste : recherche par nom ou par description, et tri par nom ou par état.
- À droite : la fiche de l'appli choisie, avec versions, taille, dossier, aperçu (sombre ou clair quand les deux existent) et boutons.
- En haut : heure de la dernière vérification, bouton « Vérifier » et réglages.
- En bas à gauche : résumé des mises à jour et « Tout mettre à jour ».

## Installer et mettre à jour les applis

| État | Boutons |
| --- | --- |
| Non installée | Installer |
| Mise à jour | Ouvrir, Mettre à jour |
| À jour ou Installée | Ouvrir, Réglages |
| Pas encore publique | aucun |

mHUB télécharge la dernière release publique, vérifie la signature Developer ID, l'équipe et l'identifiant, puis copie l'appli. Si la vérification échoue, rien n'est installé. Une mise à jour remplace l'appli là où elle se trouve.

**Attention :** « Mettre à jour » et « Tout mettre à jour » quittent les applis ouvertes, les mettent à jour et les relancent. Enregistrez votre travail avant. L'installation automatique ne touche pas aux applis ouvertes.

Pendant une installation, une entrée « Activité » apparaît à gauche. En cas d'échec, choisissez « Réessayer » ou « Fermer ».

## Ouvrir, régler, quitter

- « Réglages » ouvre les réglages de l'appli, par une adresse dédiée ou en actionnant son menu « Réglages… » (l'appli est lancée au besoin). La seconde méthode demande une autorisation, limitée à l'appli concernée si vous le souhaitez : avec macOS 27.3 ou plus récent, mHUB affiche les étapes à côté de Réglages Système ; avant, activez mHUB dans Réglages Système > Confidentialité et sécurité > Accessibilité.
- « Quitter » apparaît dans la fiche quand l'appli tourne.
- « Afficher dans le Finder » montre où elle est rangée.

## La barre des menus

L'icône porte une pastille rouge quand une mise à jour est disponible. Le menu indique le nombre d'applis installées et de mises à jour, puis liste les dix premières applis et range les autres sous « Autres applis ». Le signe ⟳ marque une appli à mettre à jour. Chaque sous-menu donne la version, « Ouvrir », « Réglages… », et selon le cas la mise à jour ou « Quitter ».

En bas du menu : « Tout mettre à jour » (s'il y a lieu), « Ouvrir le catalogue… », « Réglages de mHUB… », « À propos de mHUB » et « Quitter mHUB ».

## Réglages

![Les réglages de mHUB](img/reglages-fr.png)

| Réglage | Effet |
| --- | --- |
| Présence | Dock, barre des menus (par défaut) ou les deux |
| Installer automatiquement les mises à jour | jamais pendant qu'une appli est ouverte |
| Vérification des mises à jour | quotidienne ou manuelle |
| Dossier d'installation | par défaut `~/Applications/Applications Personnelles` |
| Ouvrir mHUB à l'ouverture de session | sans afficher de fenêtre |
| Mise à jour de mHUB | « Rechercher », puis « Installer » |

mHUB suit la langue du système (français, anglais, espagnol, italien, sinon anglais) et son thème : sombre, ou sable en mode clair.

## Dépannage

| Message ou symptôme | Que faire |
| --- | --- |
| Réseau indisponible, Téléchargement impossible | vérifier la connexion, puis « Réessayer » |
| Signature invalide : installation refusée | ne pas installer l'archive à la main ; la signaler sur GitHub |
| Impossible d'écrire dans le dossier d'installation | choisir un autre dossier dans les réglages |
| La date de « Vérifié » ne change pas | des dépôts n'ont pas répondu (réseau ou GitHub indisponible) ; réessayer plus tard |
| En attente de la fermeture de l'appli | fermer l'appli ou répondre à sa demande d'enregistrement, puis « Quitter et mettre à jour » |

## À propos

Starbudweiser & Claude Code (Anthropic). Licence MIT, © 2026 Starbudweiser. Fourni en l'état, sans garantie. Soutien facultatif : [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
