<div align="center">
  
  <img src="images/logo.png" width="250">

  <h1>Auditeur de Cohérence Médicale</h1>


</div>
<p align="center">
  Renforcer la sécurité des patients en vérifiant la cohérence entre une radiographie thoracique et son compte rendu radiologique.
</p>

---

## Sommaire

1. [But du projet](#but-du-projet)
2. [Architecture du pipeline](#architecture-du-pipeline)
3. [Sources de données](#sources-de-données)
4. [RGPD](#rgpd)
5. [Déroulement du script](#déroulement-du-script)
6. [Stockage](#stockage)
7. [Structure du dépôt](#structure-du-dépôt)
8. [Appli](#appli)
9. [Installation et exécution](#installation-et-exécution)
10. [Stack technique](#stack-technique)
11. [Certification / Présentation](#certification-présentation-du-projet)

---

<a id="but-du-projet"></a>
## But du projet [↑](#sommaire)

L'objectif est de prévenir les erreurs d'appariement documentaire en vérifiant l'alignement cross-modal entre **cliché thoracique** et **rapport radiologique**.

La dissociation des flux d'imagerie et de rédaction au sein des systèmes hospitaliers crée un risque de désynchronisation. L'architecture **multimodale** évalue conjointement les deux modalités pour quantifier la cohérence d'une paire `(radiographie, compte rendu)` et servir de **mécanisme de contrôle**.

**Périmètre** : aucune décision clinique automatisée n'est prise ; le système fonctionne comme un **dispositif d'audit** destiné à prioriser une relecture humaine.

Afin de sécuriser le rapprochement documentaire, le modèle tranche en binaire (cohérent [1] / incohérent [0]) sur chaque couple (radiographie, compte rendu) et expose un score de confiance pour prioriser les alertes.

<a id="architecture-du-pipeline"></a>
## Architecture du pipeline [↑](#sommaire)

```mermaid
flowchart TD
    A["Images"] --> D["BLOC 6 - ACM - 01 Préparation.ipynb"]
    B["Rapports"] --> D
    C["Étiquettes de pathologies"] --> D
    D --> E["BLOC 6 - ACM - 02 Modélisation BiomedCLIP.ipynb"]
    E --> F["BLOC 6 - ACM - 03 BioViL-T.ipynb"]
    F --> G["BLOC 6 - ACM - 04 Application.ipynb"]
```

<a id="sources-de-données"></a>
## Sources de données [↑](#sommaire)

Nous avons à notre disposition 3 types de sources :  
- Les images de radiographies thoraciques au format jpg
- Les rapports des radiologues au format xls dans un seul fichier
- Les étiquettes de pathologie au format json

En raison de leur volume (plus de 10 Go), les sources publiques ne sont pas stockées dans ce dépôt ; téléchargement requis avant exécution :

- **Images** :  
    Celles-ci se trouvent dans l'archive `CheXpert-v1.0-small.zip` -> https://www.kaggle.com/datasets/mimsadiislam/chexpert?select=CheXpert-v1.0-small  
- **Rapports** :  
    Ceux-ci sont regroupés au sein d'un seul fichier CSV `df_chexpert_plus_240401.csv`-> https://stanfordaimi.azurewebsites.net/datasets/5158c524-d3ab-4e02-96e9-6ee9efc110a1
- **Étiquettes de pathologies** :  
    Elles sont contenues dans l'archive `chexbert_labels.zip` -> https://stanfordaimi.azurewebsites.net/datasets/5158c524-d3ab-4e02-96e9-6ee9efc110a1
    
Les fichiers .zip sont à décompresser dans le répertoire sources et le fichier des rapports également.
Dans les fichiers JSON fournis nous utiliserons uniquement `impression_fixed.json`.

Ainsi dans le répertoire sources nous obtiendrons cette hiérarchie :  

```text
. (Racine du notebook)
└── sources/
    ├── df_chexpert_plus_240401.csv    Fichier principal contenant les rapports textuels
    ├── chexbert_labels/
    │   └── impression_fixed.json      Labels générés/structurés pour CheXbert
    └── CheXpert-v1.0-small/           Répertoire principal des imageries médicales
        ├── train/                     Images de radiographies pour l'entraînement
        └── valid/                     Images de radiographies pour la validation
```
Pour info dans les répertoires train et valid nous avons pour chaque patient un dossier avec ses radiographies regroupées par examen.

| Source | Usage | Accès | Volume | 
|---|---|---|---|
| Kaggle - Images (CheXpert Small) | Radios thoraciques au format jpg | [CheXpert-v1.0-small.zip](https://www.kaggle.com/datasets/mimsadiislam/chexpert) | 10.7 Go |
| Stanford - Rapports (CheXpert Plus) | Rapport des radiologuesau format xls | [df_chexpert_plus_240401.xls](https://stanfordaimi.azurewebsites.net/datasets/5158c524-d3ab-4e02-96e9-6ee9efc110a1) | 380 Mo |
| Stanford - Étiquettes de pathologies (CheXbert) | Fichier de labellisation au format json | [impression_fixed.json](https://lien) |  |

<a id="RGPD"></a>
## RGPD [↑](#sommaire)

Données de santé dé-identifiées à la source : usage limité à la recherche/formation, aucune ré-identification et minimisation appliquée (1 image / patient).

<a id="déroulement-du-script"></a>
## Déroulement du script [↑](#sommaire)

Le pipeline est exécuté dans l'ordre des notebooks suivant : 
1. `BLOC 6 - ACM - 01 Préparation.ipynb`
    - Installation
    - EDA
    - Construction jeu de données
2. `BLOC 6 - ACM - 02 Modélisation BiomedCLIP.ipynb`
    - Installation
    - Modèle score de similarité
    - Régression logistique
    - Cross Attention + MLP
    - Fine tuning LORA
3. `BLOC 6 - ACM - 03 BioViL-T.ipynb`
    - Installation
    - Modèle score de similarité
    - Cross Attention + MLP fusion layer
4. `BLOC 6 - ACM - 04 Application.ipynb` 

<a id="stockage"></a>
## Stockage [↑](#sommaire)

**`sources/`** Répertoire source  
**`output/chexpert_plus_dataset_sample.csv`** Fichier généré par le notebook 1, puisutilisé dans les autres notebooks


<a id="structure-du-dépôt"></a>
## Structure du dépôt [↑](#sommaire)


```
CERTIF/CDSD/BLOC 6/09 - Auditeur Cohérence Médicale/
├── .gitignore                                      liste d'exclusion pour git
├── BLOC 6 - ACM - 01 Préparation.ipynb             notebook préparation des jeux test et entrainement               
├── BLOC 6 - ACM - 02 Modélisation BiomedCLIP.ipynb notebook d'utilisation des modèles Biomed                             
├── BLOC 6 - ACM - 03 BioViL-T.ipynb                notebook d'utilisation des modèles Biovil            
├── BLOC 6 - ACM - 04 Appli.ipynb                   application hébergée sous huggingface
├── README.md                                       ce document
├── documentation                                     
│   └── BLOC 6 - ACM - 01 Préparation.pdf           version pdf du notebook
├── environnement/
│   ├── installer.py                                installation des librairies
│   └── requirements.txt                            liste des librairies utilisées
└── images/
│   └── logo.png                                    logo 
├── output/
│   └── chexpert_plus_dataset_sample.csv            fichier servant de source pour les modèles                        
└── presentation/
│   ├── BLOC 6 - Presentation - ACM Google Slide    raccourci présentation sous Google Slide
│   ├── BLOC 6 - Presentation - ACM.pdf             pdf présentation
│   └── BLOC 6 - Presentation - ACM.pptx            powerpoint présentation
└── sources/
    ├── df_chexpert_plus_240401.csv                 fichier principal contenant les rapports textuels
    ├── chexbert_labels/
    │   └── impression_fixed.json                   labels générés/structurés pour CheXbert
    └── CheXpert-v1.0-small/                        répertoire principal des imageries médicales
        ├── train/                                  images de radiographies pour l'entraînement
        └── valid/                                  images de radiographies pour la validation
```

<a id="appli"></a>
## Appli [↑](#sommaire)
<a href="https://huggingface.co/spaces/davidformation/demo-fullstack-v2" target="_blank"> Appli démo (Hugging Face) 

<a id="installation-et-exécution"></a>
## Installation et exécution [↑](#sommaire)

### Prérequis

- Python 3.11

### Installation

```bash
git clone --filter=blob:none --no-checkout https://github.com/David62690/CERTIF.git
cd CERTIF
git sparse-checkout init --cone
git sparse-checkout set "CDSD/BLOC 6/09 - Auditeur Cohérence Médicale"
git checkout main
cd "CDSD/BLOC 6/09 - Auditeur Cohérence Médicale"
python -m venv .venv
# Activer sous Windows : .venv\Scripts\activate
# Activer sous Mac/Linux : source .venv/bin/activate
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.



### Exécution

1. Ouvrir `BLOC 6 - ACM - 01 Préparation.ipynb` dans Jupyter ou VS Code.
2. Exécuter les cellules dans l'ordre, de haut en bas.
3. Les sections du notebook suivent le déroulement décrit plus haut.
4. Faire de même avec les notebooks `BLOC 6 - ACM - 02 Modélisation BiomedCLIP` et `BLOC 6 - ACM - 03 BioViL-T`

<a id="stack-technique"></a>
## Stack technique [↑](#sommaire)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-0194E2?style=for-the-badge&logo=mlflow&logoColor=white)

Librairies principales : `mlflow`, `spaces`, ...

<a id="certification-présentation-du-projet"></a>
## Certification - Présentation du projet [↑](#sommaire)

**Projet de certification - Bloc #6**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc 6 -	Direction de projets de gestion de données** du certificat de **Concepteur Développeur en Science des Données**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)

- La présentation : <a href="https://docs.google.com/presentation/d/1oTG1ZlKV7s8vioASD8j4x4R40gG9BLKxDc_dN1x1bi4/present" target="_blank"> BLOC 6 - ACM (Google Slides) </a> ou 
[BLOC 6 - ACM (PowerPoint)](./presentation/BLOC%206%20-%20Presentation%20-%20ACM.pptx)
ou 
[BLOC 6 - ACM (Pdf)](./presentation/BLOC%206%20-%20Presentation%20-%20ACM.pdf)
- Les notebooks :  
[BLOC 6 - ACM - 01 Préparation (Jupyter)](./BLOC%206%20-%20ACM%20-%2001%20Préparation.ipynb) ou [BLOC 6 - ACM - 01 Préparation (Pdf)](./documentation/BLOC%206%20-%20ACM%20-%2001%20Préparation.pdf)  
[BLOC 6 - ACM - 02 Modélisation BiomedCLIP (Jupyter)](./BLOC%206%20-%20ACM%20-%2002%20Modélisation%20BiomedCLIP.ipynb) ou [BLOC 6 - ACM - 02 Modélisation BiomedCLIP (Pdf)](./documentation/BLOC%206%20-%20ACM%20-%2002%20Modélisation%20BiomedCLIP.pdf)  
[BLOC 6 - ACM - 03 BioViL-T (Jupyter)](./BLOC%206%20-%20ACM%20-%2003%20BioViL-T.ipynb) ou [BLOC 6 - ACM - 03 BioViL-T (Pdf)](./documentation/BLOC%206%20-%20ACM%20-%2003%20BioViL-T.pdf)  
[BLOC 6 - ACM - 04 Appli (Jupyter)](./BLOC%206%20-%20ACM%20-%2004%20Appli.py) ou [BLOC 6 - ACM - 04 Appli (Pdf)](./documentation/BLOC%206%20-%20ACM%20-%2004%20Appli.pdf)