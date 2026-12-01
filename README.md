# Tableau de bord des activités Esenca Sport

Inscriptions des clubs aux événements Esenca Sport (ex-ASPH Sports), saisons 2021-2022 à 2026-2027, extraites des formulaires d'inscription Google Forms du Drive Esenca Sport.

Le tableau de bord en ligne (filtres saison, sport, événement, localité, club et recherche) : https://claude.ai/artifact/AUENkVpoNX3EQuoRzZJodx

## Contenu

| Chemin | Contenu |
|---|---|
| `data/inscriptions-esenca.json` | Une ligne par inscription d'un club à un événement ou une manche (≈ 6 100 lignes). Champs : `saison`, `sport`, `evenement`, `lieu`, `manche`, `date`, `club`, `localite`, `statut` (Présent, Inscrit, Désisté), `equipes`, `participants`, `fichier`. Le bloc `meta` décrit la source, les exclusions et les corrections. |
| `data/localites-clubs.csv` | Localité de chaque club (séparateur `;`), avec sa source : formulaire, nom, domaine email ou Romain. Vide = inconnue. |
| `data/fichiers-sources.tsv` | Les formulaires du Drive utilisés, par saison. |
| `dashboard/index.html` | La page du tableau de bord. Elle tourne dans l'environnement Artifact de Claude (`dash.*`) et ne s'ouvre pas telle quelle dans un navigateur. |
| `scripts/` | Extraction et corrections (Python 3 + openpyxl). |
| `CORRECTIONS.txt` | Journal des fusions de clubs, suppressions et regroupements d'événements. |

## Règles de nommage des clubs

- Pas d'article en tête (Sari, Gardian, Boulaie…).
- Fusions de surnoms : voir `CORRECTIONS.txt` (ex. Bocciabri et Les Touristes → Heureux Abri, Lions de Braine → Sapinière, Chevreuils → Gai Séjour).
- Les groupes G1 / G2 d'un même événement restent séparés.

## Mettre à jour

Les corrections faites à la main sont appliquées directement dans `data/inscriptions-esenca.json`. Pour une petite correction, depuis la racine du dépôt :

```sh
python3 scripts/merge.py "Ancien nom" "Nouveau nom"   # fusionne un club (JSON + CSV + journal)
python3 scripts/setloc.py "Club" "Localité"           # fixe la localité d'un club dans le CSV
```

Une nouvelle extraction complète demande de retélécharger les formulaires du Drive en .xlsx dans `dl/` (jamais versionné), puis de lancer `scripts/extract.py`, `scripts/extract2.py` et `scripts/build.py`. Les corrections de `CORRECTIONS.txt` doivent alors être réappliquées.

## Données personnelles

Le dépôt ne contient que des noms d'institutions et des nombres. Les exports bruts des formulaires (noms, emails, téléphones des éducateurs) restent hors du dépôt.
