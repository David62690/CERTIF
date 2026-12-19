<div align="center">
  
  <img src="images/logo_steam.png" width="250">

  <h1>Steam's videogames platform</h1>


</div>
<p align="center">
  Analyse du marché Steam pour le compte d'Ubisoft : recommandations stratégiques pour le lancement d'un nouveau jeu.
</p>

---

## Sommaire

1. [But du projet](#but-du-projet)
2. [Architecture du pipeline](#architecture-du-pipeline)
3. [Sources de données](#sources-de-données)
4. [Déroulement du script](#déroulement-du-script)
5. [Résultats obtenus](#résultats-obtenus)
6. [Réponses aux questions](#réponses-aux-questions)
7. [Structure du dépôt](#structure-du-dépôt)
8. [Installation et exécution](#installation-et-exécution)
9. [Stack technique](#stack-technique)
10. [Certification / Présentation](#certification---présentation-du-projet)

---
<a id="but-du-projet"></a>
## But du projet [↑](#sommaire)
L'entreprise Ubisoft souhaite lancer un nouveau jeu vidéo. On nous demande de réaliser une analyse 
globale des jeux disponibles sur la plateforme Steam, afin de mieux comprendre l'écosystème du jeu vidéo 
et les tendances actuelles.

<a id="architecture-du-pipeline"></a>
## Architecture du pipeline [↑](#sommaire)

```mermaid
flowchart TD
    A["steam_game_output.json AWS/S3"] --> B["Databricks"]
    A --> C["VSCode/Jupyter"]
```
<a id="sources-de-données"></a>
## Sources de données [↑](#sommaire)

| Source | Usage | Accès | Limite | Volume | Nb variables |
| :--- | :--- | :--- | :--- | :---: | :---: |
| AWS/S3 | Détail des jeux proposés par Steam | s3://full-stack-bigdata-datasets/Big_Data/Project_Steam/steam_game_output.json | ---  | 55 691 | 469 |

<a id="déroulement-du-script"></a>
## Déroulement du script [↑](#sommaire)

Tout le pipeline est exécuté depuis le notebook `BLOC 02 - Steam.ipynb`, dans l'ordre ci-dessous.
1. Installation (si utilisation en local sous VSCode)
2. Nettoyage et normalisation
3. Statistiques

<a id="résultats-obtenus"></a>
## Résultats obtenus [↑](#sommaire)

Voir les résultats dans le notebook sous Databricks
<a href="https://dbc-afd8a2d3-3455.cloud.databricks.com/editor/notebooks/4053449779328348?o=7474659445713104" target="_blank">  ipynb</a>
ou en consultant en version [html](./documentation/BLOC%202%20-%20Steam.html) ou en [pdf](./documentation/BLOC%202%20-%20Steam.pdf)

Voici un aperçu des résultats obtenus sous databricks :

![Chargement source](./images/chargement.png)

![Exemple de stats globales](./images/exemple_stats_globales.png)

![Exemple de stats sur les genres](./images/exemple_stats_genres.png)

![Exemple de stats sur les plateformes](./images/exemple_stats_plateformes.png)

<a id="réponses-aux-questions"></a>
## Réponses aux questions [↑](#sommaire)

### Globales
| Question | Résultat | |
|------------|----------|----------|
| Quel éditeur a publié le plus grand nombre de jeux sur Steam ? | Big Fish Games - 422 jeux | (Ubisoft 9ème avec 127 jeux)|
| Quels sont les jeux les mieux notés ? | Flowers -Le volume sur ete- | Avis 99.89 % |
|  | Touhou Fuujinroku ~ Mountain of Faith. | Avis 99.39 % |
|  | Aventura Copilului Albastru și Urât | Avis 99.37 % |
| Existe-t-il des années qui ont connu davantage de sorties ? | 2021 | 6 266 sorties |
|  | 2020 | 6 059 sorties |
|  | 2018 | 5 416 sorties |
| Comment les prix sont-ils répartis ? | Gratuit | 7 779 |
|  | 1 - 10 € | 35 938 |
|  | de 10 à 25 € | 9 925 |
|  | de 25 à 50 € | 1 720 |
|  | de 50 à 75 € | 243 |
|  | de 75 à 100 € | 48 |
|  | Au dela de 100 € | 37 |
| Quelles sont les langues les plus représentées ? | Anglais | 55 116 jeux |
|   | Allemand | 14 019 jeux |
|   | Français | 13 426 jeux |
| Existe-t-il beaucoup de jeux interdits aux moins de 16 ou 18 ans ? | 299 | 0.54 %|

### Genres
| Question | Résultat | |
|------------|----------|----------|
| Quels sont les genres les plus représentés ? | Indie | 39 681 jeux |
|   | Action | 23 759 jeux |
|   | Casual | 22 086 jeux |
| Existe-t-il des genres qui présentent un meilleur ratio d’avis positifs ? | Game Development | 82.58 |
|   | Photo Editing | 82.57 |
|   | Web Publishing | 81.91 |
| Certains éditeurs ont-ils des genres de prédilection ? | ChessBase GmbH (Strategy) | 100 % |
|   | Cherry Kiss Games (Casual) | 100 % |
|   | Attack Studio (Casual) | 100 % |
| Quels sont les genres les plus lucratifs ? | Action, Adventure | |
|   | Action | |
|   | Action, RPG | |

### Plateformes
| Question | Résultat | |
|------------|---------------|----------|
| La plupart des jeux sont-ils plutôt disponibles sur Windows, Mac et Linux ? | Windows | 99.9 % |
|  | Mac | 22.9% |
|  | Linux | 15.2% |
| Certains genres ont-ils tendance à être proposés de préférence sur certaines plateformes ? | Non |  |

---

### Recommandations pour Ubisoft

- **Genre** : Action / Adventure (le plus lucratif)
- **Plateforme** : Windows en priorité, Mac recommandé pour se différencier éventuellement
- **Prix** : Entre 10 et 25 euros
- **Langues** : EN + DE + FR


<a id="structure-du-dépôt"></a>
## Structure du dépôt [↑](#sommaire)


```
CERTIF/CDSD/BLOC 2/03 - Projet Steam/
├── .gitignore                                      liste d'exclusion pour git
├── BLOC 2 - Steam.ipynb                            code Python (pipeline complet)
├── README.md                                       ce document
├── documentation                                   visualisation au format pdf,html ou accès à Databricks
│   ├── BLOC 2 - Steam (lien databricks)            lien vers le source hébergé chez Databricks
│   ├── BLOC 2 - Steam.html                         version html si pb de consultation sur Databricks
│   └── BLOC 2 - Steam.pdf                          version pdf si pb de consultation sur Databricks
├── environnement/
│   ├── installer.py                                installation des librairies
│   └── requirements.txt                            liste des librairies utilisées
├── images/
│   ├── chargement.png                              capture d'écran Databricks (chargement des données)
│   └── exemple_stats_genres.png                    capture d'écran Databricks (stats genres les plus représentés)
│   └── exemple_stats_globales.png                  capture d'écran Databricks (stats sur les jeux les mieux notés)
│   └── exemple_stats_plateformes.png               capture d'écran Databricks (stats sur la disponibilité des jeux par plateformes)
│   └── logo_steam.png                              logo Steam
└── presentation/
    ├── BLOC 2 - Presentation - Steam Google Slide  raccourci présentation sous Google Slide
    ├── BLOC 2 - Presentation - Steam.pdf           pdf présentation
    └── BLOC 2 - Presentation - Steam.pptx          powerpoint présentation
```

<a id="installation-et-exécution"></a>
## Installation et exécution [↑](#sommaire)

### Prérequis

- Python 3.11

### Installation (pour exécution en local sous VSCode/Jupyter)

```bash
git clone --filter=blob:none --no-checkout https://github.com/David62690/CERTIF.git
cd CERTIF
git sparse-checkout init --cone
git sparse-checkout set "CDSD/BLOC 2/03 - Projet Steam"
git checkout main
cd "CDSD/BLOC 2/03 - Projet Steam"
python -m venv .venv
# Activer sous Windows : .venv\Scripts\activate
# Activer sous Mac/Linux : source .venv/bin/activate
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.



### Exécution

1. Ouvrir `BLOC 2 - Steam.ipynb` dans Jupyter ou VS Code.
2. Exécuter les cellules dans l'ordre, de haut en bas.
3. Les sections du notebook suivent le déroulement décrit plus haut : initialisation, nettoyage et normalisation puis statistiques.

<a id="stack-technique"></a>
## Stack technique [↑](#sommaire)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-%23E25A1C.svg?style=for-the-badge&logo=apache-spark&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-%23FF3621.svg?style=for-the-badge&logo=databricks&logoColor=white)

Librairies principales : `json`,`pyspark.sql (functions)`

<a id="certification---présentation-du-projet"></a>
## Certification - Présentation du projet [↑](#sommaire)

**Projet de certification - Bloc #2**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc 2 - Analyse exploratoire, descriptive et inférentielle de données** du certificat de **Concepteur Développeur en Science des Données**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)

- La présentation : <a href="https://docs.google.com/presentation/d/1AKTe8FeVxZ-zLGTmQ4n3ewwEwRWGTI0p6S0fqBC6CgU/present" target="_blank"> BLOC 2 - Steam (Google Slides) </a> ou 
[BLOC 2 - Steam (PowerPoint)](./presentation/BLOC%202%20-%20Presentation%20-%20Steam.pptx)
ou 
[BLOC 2 - Steam (Pdf)](./presentation/BLOC%202%20-%20Presentation%20-%20Steam.pdf)
- Le notebook : [BLOC 2 - Steam (Jupyter)](./BLOC%202%20-%20Steam.ipynb) ou [BLOC 2 - Steam (Pdf)](./documentation/BLOC%202%20-%20Steam.pdf) ou [BLOC 2 - Steam (html)](./documentation/BLOC%202%20-%20Steam.html)