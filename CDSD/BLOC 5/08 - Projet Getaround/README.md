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
7. [API et dashboard](#api-et-dashboard)
8. [Structure du dépôt](#structure-du-dépôt)
9. [Installation et exécution](#installation-et-exécution)
10. [Stack technique](#stack-technique)
11. [Certification / Présentation](#certification-présentation-du-projet)

---

<a id="but-du-projet"></a>
## But du projet [↑](#sommaire)
Le service client a décidé d'instaurer un délai minimal entre deux locations afin de réduire les attentes et possibles annulations de location de véhicule.  
Il nous est demandé de trouver le juste équilibre de ce délai pour réduire le mécontentement de la clientèle tout en minimisant l'impact négatif éventuel sur les revenus de Getaround et des propriétaires.  
  
De plus, l'équipe DataScience souhaite avoir une API proposant des prix optimaux aux propriétaires de véhicules, en s'appuyant sur le machine learning.

<a id="architecture-du-pipeline"></a>
## Architecture du pipeline [↑](#sommaire)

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

<a id="sources-de-données"></a>
## Sources de données [↑](#sommaire)

| Source | Usage | Accès | Limite | Volume | Nb variables |
|---|---|---|---|---|---|
| Jedha | Analyse des délais | [get_around_delay_analysis.xlsx](https://full-stack-assets.s3.eu-west-3.amazonaws.com/Deployment/get_around_delay_analysis.xlsx) | | 21 310 | 7 |
| Jedha | Liste tarifs | [get_around_pricing_project.csv](https://full-stack-assets.s3.eu-west-3.amazonaws.com/Deployment/get_around_pricing_project.csv) | | 4 843 | 14 |


<a id="déroulement-du-script"></a>
## Déroulement du script [↑](#sommaire)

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

<a id="stockage"></a>
## Stockage [↑](#sommaire)

**`sources/get_around_delay_analysis.xlsx`** Fichier des délais  
**`sources/get_around_pricing_project.csv`** Fichier des prix  

**`api/`** répertoire pour l'Api au format Streamlit/Docker  
**`api_gradio/`** répertoire pour l'Api au format Gradio

**`dashboard/`** répertoire pour le dashboard au format Streamlit/Docker  
**`dashboard_gradio/`** répertoire pour le dashboard au format Gradio

**`mlruns/`** répertoire expériences, run, paramètres des modèles

<a id="résultats-obtenus"></a>
## Résultats obtenus [↑](#sommaire)


| | Résultat |
|---|---|
| **Délais entre locations** | Recommandation : **tous les véhicules, seuil ≈ 120 min** (≈ 83 % des cas problématiques résolus pour ≈ 3 % de locations affectées), à déployer progressivement en commençant à 60 min ; variante différenciée mobile 120 / Connect 60 à tester |
| **Pricing** | Modèle suivi dans MLflow, R² ≈ 0,75, erreur moyenne ≈ 11 €/jour |
| **Industrialisation** | MLflow (traçabilité), API FastAPI documentée, environnement figé (Dockerfile), déploiement Hugging Face |

<a id="api-et-dashboard"></a>
## API et dashboard [↑](#sommaire)

- Version Docker/Streamlit sous HuggingFace  
    - Dashboard : https://davidformation-dashboard-getaround.hf.space
    - API : https://davidformation-api-getaround.hf.space
        - GET :
            - docs       : https://davidformation-api-getaround.hf.space/docs
            - état       : https://davidformation-api-getaround.hf.space/health
            - interface  : https://davidformation-api-getaround.hf.space/swagger
        - POST :
            - prediction : https://davidformation-api-getaround.hf.space/predict  
                exemple utilisation :  

                *`sous powershell :`*  

                ```powershell
                $body = '{"input": [["Citroën", 140411, 100, "diesel", "black", "convertible", true, true, false, false, true, true, true]]}'
                Invoke-RestMethod -Uri "https://davidformation-api-getaround.hf.space/predict" -Method POST -ContentType "application/json; charset=utf-8" -Body ([System.Text.Encoding]::UTF8.GetBytes($body)) 
                ```
                ```powershell
                $json = '{"input": [["Citroën", 140411, 100, "diesel", "black", "convertible", true, true, false, false, true, true, true]]}'
                [System.IO.File]::WriteAllText("$PWD\body.json", $json, (New-Object System.Text.UTF8Encoding $false))
                curl.exe -i -H "Content-Type: application/json" -X POST --data-binary "@body.json" https://davidformation-api-getaround.hf.space/predict
                ```
                ```powershell
                curl.exe -i -H "Content-Type: application/json" -X POST -d '{\"input\": [[\"Citroën\", 140411, 100, \"diesel\", \"black\", \"convertible\", true, true, false, false, true, true, true]]}' https://davidformation-api-getaround.hf.space/predict
                ```

                *`en python :`*  
                ```python
                import requests
                r = requests.post("https://davidformation-api-getaround.hf.space/predict", json={"input": [["Citroën", 140411, 100, "diesel", "black",
                  "convertible", True, True, False, False, True, True, True]]})
                print(r.json())
                ```

- Version Gradio sous HuggingFace  
    - Dashboard : https://davidformation-dashboard-gradio-getaround.hf.space
    - API : https://davidformation-api-gradio-getaround.hf.space
        - GET :
            - docs       : https://davidformation-api-gradio-getaround.hf.space/docs
            - état       : https://davidformation-api-gradio-getaround.hf.space/health
            - interface  : https://davidformation-api-gradio-getaround.hf.space/swagger
        - POST :
            - prediction : https://davidformation-api-gradio-getaround.hf.space/predict  
                exemple utilisation :  

                *`sous powershell :`*

                ```powershell
                $body = '{"input": [["Citroën", 140411, 100, "diesel", "black", "convertible", true, true, false, false, true, true, true]]}'
                Invoke-RestMethod -Uri "https://davidformation-api-gradio-getaround.hf.space/predict" -Method POST -ContentType "application/json; charset=utf-8" -Body ([System.Text.Encoding]::UTF8.GetBytes($body)) 
                ```
                ```powershell
                $json = '{"input": [["Citroën", 140411, 100, "diesel", "black", "convertible", true, true, false, false, true, true, true]]}'
                [System.IO.File]::WriteAllText("$PWD\body.json", $json, (New-Object System.Text.UTF8Encoding $false))
                curl.exe -i -H "Content-Type: application/json" -X POST --data-binary "@body.json" https://davidformation-api-gradio-getaround.hf.space/predict
                ```
                ```powershell
                curl.exe -i -H "Content-Type: application/json" -X POST -d '{\"input\": [[\"Citroën\", 140411, 100, \"diesel\", \"black\", \"convertible\", true, true, false, false, true, true, true]]}' https://davidformation-api-gradio-getaround.hf.space/predict
                ```

                *`en python :`*

                ```python
                import requests

                r = requests.post(
                "[https://davidformation-api-gradio-getaround.hf.space/predict](https://davidformation-api-gradio-getaround.hf.space/predict)",
                json={"input": [["Citroën", 140411, 100, "diesel", "black", "convertible", True, True, False, False, True, True, True]]},
                )
                print(r.json())
                ```

<a id="structure-du-dépôt"></a>
## Structure du dépôt [↑](#sommaire)


```
CERTIF/CDSD/BLOC 5/08 - Projet Getaround/
├── .gitignore                                          liste d'exclusion pour git
├── BLOC 5 - Getaround.ipynb                            code Python (pipeline complet)
├── mlflow.db                                           base SQLite pour MLFlow                                   
├── README.md                                           ce document
├── api/
│   ├── .dockerignore                                   liste des exclusions pour image docker
│   ├── app.py                                          API au format Streamlit/Docker
│   ├── Dockerfile                                      initialisation conteneur Docker
│   ├── docs_page.py                                    code pour générer le /docs
│   ├── model.joblib                                    modèle 'champion' de prédiction 
│   ├── model_info.json                                 info sur le modèle 'champion'
│   ├── README.md                                       initialisation API pour HuggingFace
│   └── requirements.txt                                liste des librairies nécessaires à l'API
├── api_gradio/
│   ├── app.py                                          API au format Gradio
│   ├── docs_page.py                                    code pour générer le /docs
│   ├── model.joblib                                    modèle 'champion' de prédiction 
│   ├── model_info.json                                 info sur le modèle 'champion'
│   ├── README.md                                       initialisation API pour HuggingFace
│   └── requirements.txt                                liste des librairies nécessaires à l'API
├── dashboard/
│   ├── .dockerignore                                   liste des exclusions pour image docker
│   ├── app.py                                          dashboard au format Streamlit/Docker
│   ├── Dockerfile                                      initialisation conteneur Docker
│   ├── README.md                                       initialisation dashboard pour HuggingFace
│   ├── requirements.txt                                liste des librairies nécessaires au dashboard
│   └── data
│       └── get_around_delay_analysis.xlsx              données source
├── dashboard_gradio/
│   ├── app.py                                          dashboard au format Gradio
│   ├── README.md                                       initialisation dashboard pour HuggingFace
│   ├── requirements.txt                                liste des librairies nécessaires au dashboard
│   └── data
│       └── get_around_delay_analysis.xlsx              données source
├── documentation                                     
│   └── BLOC 5 - Getaround.pdf                          version pdf du notebook
├── environnement/
│   ├── installer.py                                    installation des librairies
│   └── requirements.txt                                liste des librairies utilisées
└── images/
│   └── logo_getaround.png                              logo GetAround
└── presentation/
│   ├── BLOC 5 - Presentation - Getaround Google Slide  raccourci présentation sous Google Slide
│   ├── BLOC 5 - Presentation - Getaround.pdf           pdf présentation
│   └── BLOC 5 - Presentation - Getaround.pptx          powerpoint présentation
└── sources/
    ├── get_around_delay_analysis.xlsx                  fichier source des délais
    └── get_around_pricing_project.csv                  fichier source des prix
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
git sparse-checkout set "CDSD/BLOC 5/08 - Projet Getaround"
git checkout main
cd "CDSD/BLOC 5/08 - Projet Getaround"
python -m venv .venv
# Activer sous Windows : .venv\Scripts\activate
# Activer sous Mac/Linux : source .venv/bin/activate
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.



### Exécution

1. Ouvrir `BLOC 5 - Getaround.ipynb` dans Jupyter ou VS Code.
2. Exécuter les cellules dans l'ordre, de haut en bas.
3. Les sections du notebook suivent le déroulement décrit plus haut.

<a id="stack-technique"></a>
## Stack technique [↑](#sommaire)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-%233F4F75.svg?style=for-the-badge&logo=plotly&logoColor=white)
![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-FFD21E?style=for-the-badge&logoColor=black)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Gradio](https://img.shields.io/badge/Gradio-F97316?style=for-the-badge&logo=gradio&logoColor=white)

Librairies principales : `mlflow`, `spaces`, `joblib` ...

<a id="certification-présentation-du-projet"></a>
## Certification - Présentation du projet [↑](#sommaire)

**Projet de certification - Bloc #5**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc 5 - 	Industrialisation d'un algorithme d'apprentissage automatique et automatisation des processus de décision** du certificat de **Concepteur Développeur en Science des Données**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)

- La présentation : <a href="https://docs.google.com/presentation/d/1qwtonhb68CPHdcsTbZW8E479rIswwTHrvp0nktTfXDc/present" target="_blank"> BLOC 5 - Getaround (Google Slides) </a> ou 
[BLOC 5 - Getaround (PowerPoint)](./presentation/BLOC%205%20-%20Presentation%20-%20Getaround.pptx)
ou 
[BLOC 5 - Getaround (Pdf)](./presentation/BLOC%205%20-%20Presentation%20-%20Getaround.pdf)
- Le notebook : [BLOC 5 - Getaround (Jupyter)](./BLOC%205%20-%20Getaround.ipynb) ou [BLOC 5 - Getaround (Pdf)](./documentation/BLOC%205%20-%20Getaround.pdf)