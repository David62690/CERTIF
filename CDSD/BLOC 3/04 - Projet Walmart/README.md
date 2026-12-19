<div align="center">
  
  <img src="images/logo_walmart.png" width="250">

  <h1>Walmart sales</h1>


</div>
<p align="center">
  Aider l'équipe marketing de Walmart à mieux comprendre les facteurs qui influencent les ventes et à planifier ses futures campagnes.
</p>

---

## Sommaire

1. [But du projet](#but-du-projet)
2. [Architecture du pipeline](#architecture-du-pipeline)
3. [Sources de données](#sources-de-données)
4. [Déroulement du script](#déroulement-du-script)
5. [Stockage](#stockage)
6. [Résumé des performances](#résumé-des-performances)
7. [Performances](#performances)
8. [Facteurs explicatifs](#facteurs-explicatifs)
9. [Limites et pistes d'amélioration](#limites-et-pistes-d'amélioration)
10. [Utilité pour le métier](#utilité-pour-le-métier)
11. [Structure du dépôt](#structure-du-dépôt)
12. [Installation et exécution](#installation-et-exécution)
13. [Stack technique](#stack-technique)
14. [Certification / Présentation](#certification-présentation-du-projet)

---
<a id="but-du-projet"></a>
## But du projet [↑](#sommaire)
Construire un modèle de machine learning capable de prédire les ventes hebdomadaires des magasins Walmart,  
afin de mieux comprendre l'influence des indicateurs économiques sur les ventes et pour améliorer les futures campagnes marketing.

<a id="architecture-du-pipeline"></a>
## Architecture du pipeline [↑](#sommaire)

```mermaid
flowchart TD
    A["Source Walmart_Store_sales.csv"] --> B["EDA"]
    B --> C["Préparation"]
    C --> D["Modèle de base : Régression linéaire"]
    C --> E["Améliorations : Ridge et Lasso"]
    D --> F["Comparaison des modèles"]
    E --> F
    F --> G["Conseils et recommandations"]
```

<a id="sources-de-données"></a>
## Sources de données [↑](#sommaire)

| Source | Usage | Accès | Limite | Volume | Nb variables
|---|---|---|---|---|---|
| Jedha | Liste des ventes hebdomadaires | [Walmart_Store_sales.csv](https://julie-resources.s3.eu-west-3.amazonaws.com/full-stack-full-time/projects-supervised-machine-learning-ft/walmart-sales-ft/Walmart_Store_sales.csv) |  | 150 | 8 |

<a id="déroulement-du-script"></a>
## Déroulement du script [↑](#sommaire)

Tout le pipeline est exécuté depuis le notebook `BLOC 3 - Walmart.ipynb`, dans l'ordre ci-dessous.
1. Installation
2. EDA (Analyse exploratoire des données)
   - Chargement
   - Statistiques globales
   - Etude valeur cible : Ventes hebdomadaires (Weekly_Sales)
      - Distribution
      - Comparaison ventes semaines avec ou sans jour férié
      - Saisonnalité mensuelle
      - Corrélation
      - Ventes / Indicateurs économiques et environnementaux
3. Préparation
   - Nettoyage
   - Préparation jeu d'entrainement et test
   - Préparation pipeline de prétraitement
4. Modèle de base : Régression linéaire
   - Baseline moyenne et régression linéaire
   - Etude des coefficients
   - Diagnostique du modèle
5. Amélioration
   - Ridge
   - Lasso
   - Comparaisons des modèles
6. Conseils et recommandations

<a id="stockage"></a>
## Stockage [↑](#sommaire)

**`sources/Walmart_Store_sales.csv`** Fichier source 

<a id="résumé-des-performances"></a>
## Résumé des performances [↑](#sommaire)

| Modèle | R² Train | R² Test | Écart Train-Test | MAE Test | RMSE Test |
|--------|----------|---------|----------|-----------|-----------------|
| Régression Linéaire | ~0.9777 | ~0,8977 | ~0,0799 | ~145803 | ~188478 |
| Ridge (alpha = 0,01) | ~0.9776 | ~0,8984 | ~0,0792 | ~144979 | ~187863 |
| Lasso (alpha = 625,06) | ~0,9771 | ~0,9030 | ~0,0741 | ~145651 | ~183562 |

<a id="performances"></a>
## Performances [↑](#sommaire)
- Une simple régression linéaire explique environ **90 % de la variance des ventes sur le jeu de test** (R² = 0,8977). L'erreur moyenne (MAE) est d'environ **146 000 dollars par semaine et par magasin**, soit environ 12 % des ventes moyennes (1,25 M\$).
- **Ridge et Lasso n'apportent pratiquement aucun gain** (R² test passe de 0,8977 à 0,9030). Le meilleur `alpha` de Ridge n'apporte aucune régularisation notable et le Lasso n'annule que 1 coefficient sur 26. Le léger écart entre le R² d'entraînement et de test est donc modéré, et le jeu de test (27 lignes) est trop petit pour distinguer les modèles.

<a id="facteurs-explicatifs"></a>
## Facteurs explicatifs [↑](#sommaire)
- Le **magasin** est de très loin le facteur dominant : les écarts entre magasins (jusqu'à plus de 1 M$ par semaine, par ex. magasins 5, 9, 3 et 16 en bas ; 10, 14 et 4 en haut) dépassent largement l'effet de tous les indicateurs économiques.
- Hors magasin, les effets sont nettement plus modestes (de l'ordre de 50 000 à 70 000 $ par écart-type) : `Unemployment` (−70 000 $), `Month` (+67 000 $), `Temperature` (−60 000 $), la semaine fériée (+51 000 $) puis `CPI` (+49 000 $). `Fuel_Price` a un effet quasi nul.
- Attention : le `CPI` a une corrélation simple négative (−0,29) mais un coefficient positif dans le modèle. Il vaut environ 130 ou 215 selon le magasin : il sert surtout de marqueur du magasin (zone géographique), tout comme le chômage, ce qui rend leur interprétation causale fragile. Seules 9 observations sont des semaines fériées, ce qui empêche de conclure sur cet effet.

<a id="limites-et-pistes-d'amélioration"></a>
## Limites et pistes d'amélioration [↑](#sommaire)
- Très petit échantillon (150 lignes, 131 après nettoyage) et nombreuses valeurs manquantes imputées (médiane / valeur la plus fréquente).
- Le filtre ±3σ imposé sur le chômage **supprime tous les enregistrements du magasin 12** : le modèle ne peut donc pas prédire ce magasin. À discuter avec le métier (conserver ces lignes, ou utiliser un seuil robuste).
- Le nettoyage (valeurs aberrantes, imputation des dates manquantes par la médiane) est fait avant la séparation train / test : la fuite de données est minime ici, mais à corriger dans un pipeline de production.
- `DayOfWeek` a été retirée (toutes les semaines sont des vendredis).
- Les variables de date (année, mois, jour) sont utilisées comme numériques, sans saisonnalité explicite ; avec davantage de données, des variables de saisonnalité (semaine de l'année, fêtes) et des modèles non linéaires (arbres, boosting) seraient à tester.

<a id="utilité-pour-le-métier"></a>
## Utilité pour le métier [↑](#sommaire)
 Le modèle permet d'estimer rapidement un niveau de ventes de référence par magasin (à ± 146 000 $ environ) et montre que les actions marketing doivent d'abord être **adaptées magasin par magasin** plutôt que pilotées par les seuls indicateurs macro-économiques.


---

<a id="structure-du-dépôt"></a>
## Structure du dépôt [↑](#sommaire)


```
CERTIF/CDSD/BLOC 03/04 - Projet Walmart/
├── .gitignore                                        liste d'exclusion pour git
├── BLOC 3 - Walmart.ipynb                            code Python (pipeline complet)
├── README.md                                         ce document
├── documentation/
│   └── BLOC 3 - Walmart.pdf                          version PDF du notebook
├── environnement/
│   ├── installer.py                                  installation des librairies
│   └── requirements.txt                              liste des librairies utilisées
└── images/
│   └── logo_walmart.png                              logo Walmart
└── presentation/
│   ├── BLOC 3 - Presentation - Walmart Google Slide  raccourci présentation sous Google Slide
│   ├── BLOC 3 - Presentation - Walmart.pdf           pdf présentation
│   └── BLOC 3 - Presentation - Walmart.pptx          powerpoint présentation
└── sources/
    └── Walmart_Store_sales.csv                       fichier ventes hebdomadaires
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
git sparse-checkout set "CDSD/BLOC 3/04 - Projet Walmart"
git checkout main
cd "CDSD/BLOC 3/04 - Projet Walmart"
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.



### Exécution

1. Ouvrir `BLOC 3 - Walmart.ipynb` dans Jupyter ou VS Code.
2. Exécuter les cellules dans l'ordre, de haut en bas.
3. Les sections du notebook suivent le déroulement décrit plus haut : Installation, EDA, Préparation, Régression linéaire, Améliorations, Conseils et recommandations

<a id="stack-technique"></a>
## Stack technique [↑](#sommaire)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=Matplotlib&logoColor=black)
![Seaborn](https://img.shields.io/badge/seaborn-%234C72B0.svg?style=for-the-badge&logo=python&logoColor=white)

Librairies principales : `train_test_split`,`GridSearchCV`,`Pipeline`,`LinearRegression`,`Ridge`,`Lasso` ...



<a id="certification-présentation-du-projet"></a>
## Certification - Présentation du projet [↑](#sommaire)

**Projet de certification - Bloc #3**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc 3 - Analyse prédictive de données structurées par l'intelligence artificielle** du certificat de **Concepteur Développeur en Science des Données**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)

- La présentation : <a href="https://docs.google.com/presentation/d/194BttSAc0zZvnZQVbpLGtkUztOr64WbI1aTwA-egvUA/present" target="_blank"> BLOC 3 - Walmart (Google Slides) </a> ou 
[BLOC 3 - Walmart (PowerPoint)](./presentation/BLOC%203%20-%20Presentation%20-%20Walmart.pptx)
ou 
[BLOC 3 - Walmart (Pdf)](./presentation/BLOC%203%20-%20Presentation%20-%20Walmart.pdf)
- Le notebook : [BLOC 3 - Walmart (Jupyter)](./BLOC%203%20-%20Walmart.ipynb) ou [BLOC 3 - Walmart (Pdf)](./documentation/BLOC%203%20-%20Walmart.pdf)