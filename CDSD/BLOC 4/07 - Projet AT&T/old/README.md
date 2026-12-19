<div align="center">
  
  <img src="images/logo_at&t.png" width="250">

  <h1>AT&T Spam Detector</h1>


</div>
<p align="center">
  Concevoir un détecteur de spams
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
Pouvoir prédire si un sms est légitime (ham) ou non (spam) grâce à des modèles d'apprentissage profond.

<a id="architecture-du-pipeline"></a>
## Architecture du pipeline [↑](#sommaire)

```mermaid
flowchart TD
    A["Source spam.csv"] --> B["EDA"]
    B --> C["Prétraitement"]
    C --> D["Baseline \n TF-IDF + régression logistique"]
    C --> E["Modèle 1 \n Embedding + Max-pooling"]
    C --> F["Modèle 2 \n Embedding + BiLSTM"]
    C --> G["Modèle 3 \n DistilBERT"]
    D --> H["Comparaison des modèles"]
    E --> H
    F --> H
    G --> H
    H --> I["Conclusions"]
```

<a id="sources-de-données"></a>
## Sources de données [↑](#sommaire)

| Source | Usage | Accès | Limite | Volume | Nb variables |
|---|---|---|---|---|---|
| Jedha | Liste SMS | [spam.csv](https://full-stack-bigdata-datasets.s3.eu-west-3.amazonaws.com/Deep+Learning/project/spam.csv) | Anglais, jeu ancien | 5 572 | 5 |

<a id="déroulement-du-script"></a>
## Déroulement du script [↑](#sommaire)

Tout le pipeline est exécuté depuis le notebook `BLOC 4 - AT&T.ipynb`, dans l'ordre ci-dessous.
1. Installation
2. EDA (Analyse exploratoire des données)
   - Statistiques globales
   - Nettoyage
   - Distribution du label
   - Etude des messages
3. Prétraitement
   - Encodage
   - Préparation jeu d'entrainement, validation et test
   - Transformation texte en matrices
4. Baseline - TF-IDF + régression logistique
5. Modèle 1 - Réseau de neurones simple avec Embedding + Max-pooling
   - Pondération des classes
   - Configuration apprentissage
   - Entrainement
6. Modèle 2 – Embedding appris + BiLSTM
7. Modèle 3 – Transfert d'apprentissage avec DistilBERT
8. Comparaison des modèles
9. Conclusion

<a id="stockage"></a>
## Stockage [↑](#sommaire)

**`sources/spam.csv`** Fichier source  
**`archivePyTorch/embeddings_distilbert.pt`** Sauvegarde vecteurs Distilbert

<a id="résultats-obtenus"></a>
## Résultats obtenus [↑](#sommaire)
Une baseline TF-IDF + régression logistique égale ou dépasse des réseaux bien plus lourds (F1 test de 0.9688 contre 0.8972 à 0.9347 au seuil de 0.5), car le spam se reconnaît surtout à ses mots et à ses chiffres, pas à leur ordre. DistilBERT gelé a la meilleure AUC (0.9978) et le meilleur rappel (0.9796) ; son F1 au seuil de 0.5 (0.8972, 20 SMS légitimes bloqués) est le plus bas, mais le seuil en est la cause : réglé sur la validation (0.865), il atteint 0.9645 en test, proche de TF-IDF (0.9688) sans écart démontré.

Limites : un seul découpage officiel, seulement 98 spams en test (IC95 de TF-IDF chevauchant ceux du BiLSTM et du modèle 1 ; au seuil de 0.5, seul DistilBERT est nettement distancé), F1 de test favorable par rapport à la validation (0,9368) et à la validation croisée (0,937), 38 SMS de test (4,9 %) quasi identiques à un SMS d'entraînement, jeu de données ancien en anglais. Un essai d'augmentation de données simple n'a pas amélioré la baseline.

Perspectives : choisir le seuil sur la validation, fine-tuner les dernières couches de DistilBERT, validation croisée.

<a id="structure-du-dépôt"></a>
## Structure du dépôt [↑](#sommaire)


```
CERTIF/CDSD/BLOC 4/07 - Projet AT&T/
├── .gitignore                                     liste d'exclusion pour git
├── BLOC 4 - AT&T.ipynb                            code Python (pipeline complet)
├── README.md                                      ce document
├── archivePyTorch/
│   └── embeddings_distilbert.pt                   Sauvegarde vecteurs Distilbert
├── documentation                                     
│   └── BLOC 4 - AT&T.pdf                          version pdf du notebook
├── environnement/
│   ├── installer.py                               installation des librairies
│   └── requirements.txt                           liste des librairies utilisées
└── images/
│   └── logo_at&t.png                              logo AT&T
└── presentation/
│   ├── BLOC 4 - Presentation - AT&T Google Slide  raccourci présentation sous Google Slide
│   ├── BLOC 4 - Presentation - AT&T.pdf           pdf présentation
│   └── BLOC 4 - Presentation - AT&T.pptx          powerpoint présentation
└── sources/
    └── spam.csv                                   fichier source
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
git sparse-checkout set "CDSD/BLOC 4"
git checkout main
cd "CDSD/BLOC 4/07 - Projet AT&T"
python -m venv .venv
# Activer sous Windows : .venv\Scripts\activate
# Activer sous Mac/Linux : source .venv/bin/activate
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.



### Exécution

1. Ouvrir `BLOC 4 - AT&T.ipynb` dans Jupyter ou VS Code.
2. Exécuter les cellules dans l'ordre, de haut en bas.
3. Les sections du notebook suivent le déroulement décrit plus haut.

<a id="stack-technique"></a>
## Stack technique [↑](#sommaire)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=Matplotlib&logoColor=black)
![TensorFlow](https://img.shields.io/badge/TensorFlow-%23FF6F00.svg?style=for-the-badge&logo=TensorFlow&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-%23EE4C2C.svg?style=for-the-badge&logo=PyTorch&logoColor=white)
![HuggingFace](https://img.shields.io/badge/Hugging%20Face-%23FFD21E.svg?style=for-the-badge&logo=huggingface&logoColor=black)


Librairies principales : `pandas`, `numpy`, `scikit-learn` (`TfidfVectorizer`, `LogisticRegression`), `keras` / `tensorflow`, `torch` (`TensorDataset`), `transformers` (`AutoTokenizer`, `AutoModel`)

<a id="certification-présentation-du-projet"></a>
## Certification - Présentation du projet [↑](#sommaire)

**Projet de certification - Bloc #4**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc 4 - Analyse prédictive de données non-structurées par l'intelligence artificielle** du certificat de **Concepteur Développeur en Science des Données**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)

- La présentation : <a href="https://docs.google.com/presentation/d/1cB0i8IGgZAwpRlYB6-V-afUA5oB7uX7y-fM0_5ruzdA/present" target="_blank"> BLOC 4 - AT&T (Google Slides) </a> ou 
[BLOC 4 - AT&T (PowerPoint)](./presentation/BLOC%204%20-%20Presentation%20-%20AT&T.pptx)
ou 
[BLOC 4 - AT&T (Pdf)](./presentation/BLOC%204%20-%20Presentation%20-%20AT&T.pdf)
- Le notebook : [BLOC 4 - AT&T (Jupyter)](./BLOC%204%20-%20AT&T.ipynb) ou [BLOC 4 - AT&T (Pdf)](./documentation/BLOC%204%20-%20AT&T.pdf)