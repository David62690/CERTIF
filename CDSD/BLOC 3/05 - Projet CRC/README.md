<div align="center">
  
  <img src="images/logo_dsw.png" width="250">

  <h1>Conversion rate challenge</h1>


</div>
<p align="center">
  Comprendre le comportement des visiteurs du site datascienceweekly.org afin de déterminer si l'utilisateur va s'abonner ou non.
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
Tester plusieurs modèles de prédiction, sélectionner le plus performant en utilisant la métrique du **F1-score**, et enfin proposer différentes actions concrètes et recommandations que l'équipe du site pourrait mettre en place pour améliorer le taux de conversion.

<a id="architecture-du-pipeline"></a>
## Architecture du pipeline [↑](#sommaire)

```mermaid
flowchart TD
    A["conversion_data_train.csv\nJeu étiqueté"] --> B["EDA"]
    B --> C["Préparation"]
    C --> D["Modèle de base : Régression logistique"]
    C --> E["Améliorations : Random Forest, Gradient Boosting ..."]
    D --> F["Choix meilleur modèle"]
    E --> F
    F --> G["Conseils et recommandations"]
    G --> H["Entrainement final"]
    I["conversion_data_test.csv\nJeu non étiqueté"] --> H
    H --> K["Fichier 'challenge'"]
```
<a id="sources-de-données"></a>
## Sources de données [↑](#sommaire)

| Source | Usage | Accès | Limite | Volume | Nb variables |
|---|---|---|---|---|---|
| Jedha | Jeu étiqueté | [conversion_data_train.csv](https://julie-resources.s3.eu-west-3.amazonaws.com/full-stack-full-time/projects-supervised-machine-learning-ft/conversion-rate-challenge-ft/conversion_data_train.csv) | | 284580 | 6 |
| Jedha | Jeu à prédire | [conversion_data_test.csv](https://julie-resources.s3.eu-west-3.amazonaws.com/full-stack-full-time/projects-supervised-machine-learning-ft/conversion-rate-challenge-ft/conversion_data_test.csv) | | 31620 | 5 |

<a id="déroulement-du-script"></a>
## Déroulement du script [↑](#sommaire)

Tout le pipeline est exécuté depuis le notebook `BLOC 3 - CRC.ipynb`, dans l'ordre ci-dessous.

1. Installation
2. EDA (Analyse exploratoire des données)
   - Chargement
   - Statistiques globales
   - Etude de la colonne cible : 'converted' (conversion)
      - Calcul taux de conversion global
      - Distribution du taux de conversion
      - Conversion suivant nombre de pages consultées et âge
      - Corrélation
3. Préparation
   - Nettoyage
   - Préparation jeu d'entrainement et test
   - Préparation pipeline de prétraitement
4. Modèle de base : Régression logistique
   - Baseline
5. Améliorations
   - Calcul du meilleur seuil, Régression logistique pondérée, Random Forest et Gradient Boosting
   - Optimisation hyperparamètres par GridSearch
   - Comparaisons des modèles et choix du meilleur modèle
   - Évaluation finale sur le jeu de test
6. Conseils et recommandations
7. Entrainement final
   - Réentrainement sur toutes les données étiquetées (train + test)
   - Prédiction sur données non étiquetées
   - Création fichier challenge

<a id="stockage"></a>
## Stockage [↑](#sommaire)

**`source/conversion_data_train.csv`** Fichier source avec étiquette

**`source/conversion_data_test.csv`** Fichier source sans étiquette

**`source/fichier_challenge.csv`** Fichier 'challenge' en sortie 

<a id="résultats-obtenus"></a>
## Résultats obtenus [↑](#sommaire)
  1. **Engagement (nombre de pages visitées)** : de très loin le facteur n°1. Inciter les visiteurs à consulter davantage de pages (articles liés, recommandations ...) serait le levier le plus puissant. (40% des visiteurs ne consultent que 1 à 3 pages et ne convertissent quasiment jamais)
  2. **Nouveaux utilisateurs** : leurs chances de conversion sont ≈ 5 fois plus faibles que celles des récurrents. Proposer l'inscription plus tôt et mieux (bandeau, pop-up après quelques pages lues) peut réduire l'écart.
  3. **Chine** : C'est le plus gros manque à gagner : à investiguer en priorité (langue, contenu, parcours d'inscription, accessibilité du site depuis la Chine).
  4. **Âge** : les plus jeunes convertissent un peu plus (coefficient négatif) ; adapter contenu et canaux à ce public.

`Recommandation principale`
Le levier le plus puissant est d'augmenter le nombre de pages visitées par session.
Améliorer la navigation interne du site est la priorité absolue pour améliorer le taux
de conversion à court terme.

<a id="structure-du-dépôt"></a>
## Structure du dépôt [↑](#sommaire)


```
CERTIF/CDSD/BLOC 3/05 - Projet CRC/
├── .gitignore                                     liste d'exclusion pour git
├── BLOC 3 - CRC.ipynb                             code Python (pipeline complet)
├── README.md                                      ce document
├── documentation/
│   └── BLOC 3 - CRC.pdf                           version PDF du notebook
├── environnement/
│   ├── installer.py                               installation des librairies
│   └── requirements.txt                           liste des librairies utilisées
└── images/
│   └── logo_dsw.png                               logo datascienceweekly
└── presentation/
│   ├── BLOC 3 - Presentation - CRC Google Slide   raccourci présentation sous Google Slide
│   ├── BLOC 3 - Presentation - CRC.pdf            présentation pdf
│   └── BLOC 3 - Presentation - CRC.pptx           powerpoint présentation
└── sources/
    ├── conversion_data_test.csv                   source non étiquetée
    ├── conversion_data_train.csv                  source étiquetée
    └── fichier_challenge.csv                      fichie de sortie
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
git sparse-checkout set "CDSD/BLOC 3/05 - Projet CRC"
git checkout main
cd "CDSD/BLOC 3/05 - Projet CRC"
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.



### Exécution

1. Ouvrir `BLOC 3 - CRC.ipynb` dans Jupyter ou VS Code.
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

Librairies principales : `train_test_split`,`GridSearchCV`,`Pipeline`,`LogisticRegression`,`RandomForestClassifier`,`HistGradientBoostingClassifier` ...

<a id="certification-présentation-du-projet"></a>
## Certification - Présentation du projet [↑](#sommaire)

**Projet de certification - Bloc #3**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc 3 - Analyse prédictive de données structurées par l'intelligence artificielle** du certificat de **Concepteur Développeur en Science des Données**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)

- La présentation : <a href="https://docs.google.com/presentation/d/1rw7oNvT0ld6yyfem6S8Cm1M-FHQYho8ED_dkbbMIrBE/present" target="_blank"> BLOC 3 - CRC (Google Slides) </a> ou 
[BLOC 3 - CRC (PowerPoint)](./presentation/BLOC%203%20-%20Presentation%20-%20CRC.pptx)
ou 
[BLOC 3 - CRC (Pdf)](./presentation/BLOC%203%20-%20Presentation%20-%20CRC.pdf)
- Le notebook : [BLOC 3 - CRC (Jupyter)](./BLOC%203%20-%20CRC.ipynb) ou [BLOC 3 - CRC (Pdf)](./documentation/BLOC%203%20-%20CRC.pdf)

