<div align="center">
  
  <img src="images/logo_getaround.png" width="250">

  <h1>GetAround Analysis</h1>


</div>
<p align="center">
  Réduire le mécontentement des utilisateurs dû aux restitutions tardives des véhicules et optimiser les tarifs.
</p>

---

## Sommaire

1. [But du projet](#but-du-projet)
2. [Architecture du pipeline](#architecture-du-pipeline)
3. [Sources de données](#sources-de-données)
4. [Déroulement du script](#déroulement-du-script)
5. [Stockage](#stockage)
6. [Résultats obtenus](#résultats-obtenus)
6. [Structure du dépôt](#structure-du-dépôt)
7. [Installation et exécution](#installation-et-exécution)
8. [Conformité au RGPD](#conformité-au-rgpd)
9. [Stack technique](#stack-technique)
10. [Certification / Présentation](#certification---présentation-du-projet)

---

## But du projet
Le service client a décidé d'instaurer un délai minimal entre deux locations afin de réduire les attentes et possibles annulations de location de véhicule.  
Il nous est demandé de trouver le juste équilibre de ce délai pour réduire le mécontentement de la clientèle tout en minimisant l'impact négatif éventuel sur les revenus de Getaround et des propriétaires.  
  
De plus, l'équipe DataScience souhaite avoir une API proposant des prix optimaux aux propriétaires de véhicules, en s'appuyant sur le machine learning.


## Architecture du pipeline

```mermaid
flowchart TD
    A["get_around_delay_analysis.xlsx"] --> B["EDA"]
    B --> C["Simulation\nSeuil & périmètre"]

    C --> D["Appli (Streamlit)\ndashboard/app.py"]
    C --> E["get_around_pricing_project.csv"]
    C --> F["Appli (Gradio)\ndashboard_gradio/app.py"]

    E --> G["EDA"] 
    G --> H["Prétraitement"]

    H --> I["Modèle 1 \n Ridge"]
    H --> J["Modèle 2 \n Random Forest"]
    H --> K["Modèle 3 \n HistGradient"]

    I --> L["Comparaison des modèles"]
    J --> L
    K --> L
    L --> M["Réentrainement complet"]

    M --> N["MLFlow"]
    N --> P["Sauvegarde modèle en local"]
    P --> O["Création API"]
    
    O --> Q["API (Streamlit)\napi/app.py"]
    O --> R["Préparation déploiement"]
    O --> S["API (Gradio)\napi_gradio/app.py"]

    R --> U["Conclusions"]
    
    Q --> T["Déploiement Streamlit"]
    S --> V["Déploiement Gradio"]
    D --> T
    F --> V
```

## Sources de données

| Source | Usage | Accès | Limite | Volume | Nb variables |
|---|---|---|---|---|---|
| Jedha | Analyse des délais | [get_around_delay_analysis.xlsx](https://full-stack-assets.s3.eu-west-3.amazonaws.com/Deployment/get_around_delay_analysis.xlsx) | | 21 311 | 7 |
| Jedha | Liste tarifs | [get_around_prix_project.csv](https://full-stack-assets.s3.eu-west-3.amazonaws.com/Deployment/get_around_prix_project.csv) | | 4 843 | 15 |


## Déroulement du script

Tout le pipeline est exécuté depuis le notebook `BLOC 5 - Getaround.ipynb`, dans l'ordre ci-dessous.
1. Installation  
2. Etude sur les retards
   - Chargement
   - EDA
   - Fréquence des retards
   - Impact sur conducteur suivant
   - Simulation seuil/périmètre
   - Comparaison scénarios
   - Dashboard manipulation seuil/périmètre
3. Etude sur les prix
   - Chargement
   - EDA
   - Modèles, validation croisée et MLFLOW
   - Enregistrement Model Registry
4. API Prédiction
5. Préparation déploiement
6. Déploiement (Hugging Face)
7. Adresses API et dashboard
8. Conclusions 


## Stockage

**`get_around_delay_analysis.xlsx`** Fichier des délais
**`source/get_around_pricing_project.csv`** Fichier des prix 

**`EXPLIQUER LES REPERTOIRES`** Fichier des délais



## Résultats obtenus


## Structure du dépôt


```
CERTIF/XXXX/BLOC XX/XX - Projet xxxxxx/
├── .gitignore                                  liste d'exclusion pour git
├── BLOC X - xxxxxx.ipynb                       code Python (pipeline complet)
├── README.md                                   ce document
├── environnement/
│   ├── installer.py                            installation des librairies
│   └── requirements.txt                        liste des librairies utilisées
└── images/
│   └── xxx.png                                 logo xxxx
└── presentation/
│   ├── BLOC X - xxxxxx Google Slide            raccourci présentation sous Google Slide
│   └── BLOC X - xxxxxx.pptx                    powerpoint présentation
└── sources/
    ├── xxx.xxx                                 xxx
    ├── autres                                  autre
    └── autre                                   autre
```


## Installation et exécution

### Prérequis

- Python 3.11

### Installation

```bash
git clone <url-du-depot>
cd "xx - Projet xxxxxx"
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.



### Exécution

1. Ouvrir `BLOC X - xxxxxx.ipynb` dans Jupyter ou VS Code.
2. Exécuter les cellules dans l'ordre, de haut en bas.
3. Les sections du notebook suivent le déroulement décrit plus haut : xxx, xxx, ....

## Conformité au RGPD

blabla


## Stack technique

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)

Librairies principales : `xxx.xxx`




## Certification - Présentation du projet

**Projet de certification - Bloc #XXXX**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc X - ** du certificat de **Concepteur Développeur en Science des Données ou AIA**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)
- La présentation : <a href="https://docs.google.com/presentation/d/xxx/present" target="_blank">  Présentation BLOC X - xxxxxx (Google Slides) </a> ou 
[`BLOC X - xxxxxx.pptx (PowerPoint)`](./presentation/BLOC%20XXXXXXX%20-%xxxxxx.pptx)
- Le notebook : [`BLOC X - xxxxxx.ipynb`](./BLOC%202%20-%xxxxxx.ipynb)