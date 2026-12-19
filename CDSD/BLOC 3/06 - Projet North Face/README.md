<div align="center">
  
  <img src="images/logo_northface.png" width="250">

  <h1>The North Face ecommerce</h1>


</div>
<p align="center">
  Stimuler les ventes en ligne sur le site : https://www.thenorthface.fr/
</p>

---

## Sommaire

1. [But du projet](#but-du-projet)
2. [Architecture du pipeline](#architecture-du-pipeline)
3. [Sources de données](#sources-de-données)
4. [Déroulement du script](#déroulement-du-script)
5. [Stockage](#stockage)
6. [Résultats obtenus](#résultats-obtenus)
7. [Structure du dépôt](#structure-du-dépôt)
8. [Installation et exécution](#installation-et-exécution)
9. [Stack technique](#stack-technique)
10. [Certification / Présentation](#certification-présentation-du-projet)

---

<a id="but-du-projet"></a>
## But du projet [↑](#sommaire)
Déployer un système de recommandation permettant de suggérer aux utilisateurs des produits complémentaires, similaires à ceux pour lesquels ils ont déjà manifesté un intérêt.  
Améliorer la structure du catalogue de produits grâce à l'extraction de thématiques.

Pour cela nous allons : 
1. Identifier des groupes de produits aux descriptions similaires (clustering).
2. Construire un système de recommandation simple basé sur ces groupes.
3. Extraire les thèmes latents du corpus avec la modélisation thématique (LSA).

<a id="architecture-du-pipeline"></a>
## Architecture du pipeline [↑](#sommaire)

```mermaid
flowchart TD
    A["Source sample_data.csv"] --> B["EDA"]
    B --> C["Prétraitement"]
    C --> D["Vectorisation\nTF-IDF"]
    D --> E["Identification groupes\nDBSCAN"]
    E --> F["Système de recommandations"]
    F --> G["Modélisation thématique\nPipeline LSA"]
```

<a id="sources-de-données"></a>
## Sources de données [↑](#sommaire)

| Source | Usage | Accès | Limite | Volume | Nb variables |
|---|---|---|---|---|---|
| Kaggle | Liste des produits |[sample-data.csv](https://www.kaggle.com/datasets/cclark/product-item-data)| | 500 | 2 |

<a id="déroulement-du-script"></a>
## Déroulement du script [↑](#sommaire)

Tout le pipeline est exécuté depuis le notebook `BLOC 3 - North Face.ipynb`, dans l'ordre ci-dessous.

1. Installation
2. EDA (Analyse exploratoire des données)
3. Prétraitement
   - Chargement modèle
   - Nettoyage html
4. Vectorisation TF-IDF
5. Identification des groupes
   - DBSCAN
   - Visualisation
6. Système de recommandation
7. Modélisation thématique (LSA)
   - Pipeline LSA
   - Importance du thème / corpus
   - Visualisation
8. Synthèse et conclusions

<a id="stockage"></a>
## Stockage [↑](#sommaire)

**`sources/sample-data.csv`** Fichier source 

<a id="résultats-obtenus"></a>
## Résultats obtenus [↑](#sommaire)
**Partie 1 - Clustering DBSCAN :**
L'algorithme a identifié des clusters cohérents avec un faible taux d'outliers. 

**Partie 2 - Système de recommandation :**
La fonction `find_similar_items` propose les 5 produits les plus similaires au sein du même cluster, triés par similarité cosinus décroissante. 

**Partie 3 - Modélisation thématique LSA :**
Cette modélisation est complémentaire au clustering car elle permet une représentation multi-thèmes de chaque produit.

<a id="structure-du-dépôt"></a>
## Structure du dépôt [↑](#sommaire)


```
CERTIF/CDSD/BLOC 3/06 - Projet North Face/
├── .gitignore                                           liste d'exclusion pour git
├── BLOC 3 - North Face.ipynb                            code Python (pipeline complet)
├── README.md                                            ce document
├── documentation                                     
│   └── BLOC 3 - North Face.pdf                          version pdf du notebook
├── environnement/
│   ├── installer.py                                     installation des librairies
│   └── requirements.txt                                 liste des librairies utilisées
├── images/
│   └── logo_northface.png                               logo The North Face
├── presentation/
│   ├── BLOC 3 - Presentation - North Face Google Slide  raccourci présentation sous Google Slide
│   ├── BLOC 3 - Presentation - North Face.pdf           pdf présentation
│   └── BLOC 3 - Presentation - North Face.pptx          powerpoint présentation
└── sources/
    └── sample_data.csv                                  fichier source

```

<a id="installation-et-exécution"></a>
## Installation et exécution [↑](#sommaire)

### Prérequis

- Python 3.11

### Installation

```bash
git clone --filter=blob:none --no-checkout https://github.com/David62690/CERTIF.git
cd CERTIF
git sparse-checkout init --cone
git sparse-checkout set "CDSD/BLOC 3/06 - Projet North Face"
git checkout main
cd "CDSD/BLOC 3/06 - Projet North Face"
python -m venv .venv
# Activer sous Windows : .venv\Scripts\activate
# Activer sous Mac/Linux : source .venv/bin/activate
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.



### Exécution

1. Ouvrir `BLOC 3 - North Face.ipynb` dans Jupyter ou VS Code.
2. Exécuter les cellules dans l'ordre, de haut en bas.
3. Les sections du notebook suivent le déroulement décrit plus haut.

<a id="stack-technique"></a>
## Stack technique [↑](#sommaire)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=Matplotlib&logoColor=black)
![Seaborn](https://img.shields.io/badge/seaborn-%234C72B0.svg?style=for-the-badge&logo=python&logoColor=white)
![spaCy](https://img.shields.io/badge/spaCy-09A3D5?style=for-the-badge&logo=spacy&logoColor=white)
![WordCloud](https://img.shields.io/badge/WordCloud-2F3640?style=for-the-badge&logo=python&logoColor=ffdd54)

Librairies principales : `TfidfVectorizer`, `DBSCAN`, `cosine_similarity` ...

<a id="certification-présentation-du-projet"></a>
## Certification - Présentation du projet [↑](#sommaire)

**Projet de certification - Bloc #3**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc 3 - Analyse prédictive de données structurées par l'intelligence artificielle** du certificat de **Concepteur Développeur en Science des Données**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)

- La présentation : <a href="https://docs.google.com/presentation/d/1OOHLlxPJQWV-4apvw-aHnOe6rH_3mJgecqsQFkaUFbA/present" target="_blank"> BLOC 3 - North Face (Google Slides) </a> ou 
[BLOC 3 - North Face (PowerPoint)](./presentation/BLOC%203%20-%20Presentation%20-%20North%20Face.pptx)
ou 
[BLOC 3 - North Face (Pdf)](./presentation/BLOC%203%20-%20Presentation%20-%20North%20Face.pdf)
- Le notebook : [BLOC 3 - North Face (Jupyter)](./BLOC%203%20-%20North%20Face.ipynb) ou [BLOC 3 - North Face (Pdf)](./documentation/BLOC%203%20-%20North%20Face.pdf)

