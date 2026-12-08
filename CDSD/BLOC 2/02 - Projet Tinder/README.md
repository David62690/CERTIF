<div align="center">
  
  <img src="images/Tinder-Symbole.png" width="250">

  <h1>Speed Dating with Tinder</h1>


</div>
<p align="center">
  Le département marketing de Tinder fait face à une diminution du taux de match et aimerait y remédier.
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

<a id="but-du-projet"></a>
## But du projet [↑](#sommaire)
Le département marketing de **Tinder** fait face à une diminution du taux de matchmaking ("matchs"). Afin d'en comprendre les causes, une grande étude de *speed dating* a été menée. Chaque participant effectue des rencontres de 4 minutes et indique s'il souhaite revoir son/sa partenaire pour un second rendez-vous, tout en évaluant plusieurs attributs (Attractivité, Sincérité, Intelligence, Fun, Ambition, Intérêts Partagés).

Ce projet va donc analyser les données collectées lors de l'expérience menée par l'université de Columbia entre 2002 et 2004 pour identifier les facteurs influençant la décision de prise d'un second rendez-vous.

Pour nous aider dans la démarche le département marketing s'est posé les questions suivantes :

| # | Question ? |
|---|------------|
| Q1 | Quels sont les critères les moins désirables chez un partenaire ? Cela diffère-t-il selon le genre ? |
| Q2 | Quelle importance les gens accordent-ils à l'attractivité par rapport à son impact réel ? |
| Q3 | Les intérêts communs comptent-ils plus que la même origine raciale ? |
| Q4 | Les gens peuvent-ils estimer correctement leur valeur perçue sur le marché des rencontres ? |
| Q5 | Vaut-il mieux être le premier ou le dernier speed date de la soirée ? |

<a id="architecture-du-pipeline"></a>
## Architecture du pipeline [↑](#sommaire)

```mermaid
flowchart TD
    A["Etude expérience speed dating<br/><i>fichier csv</i>"] --> B["Chargement<br/><i>Pandas</i>"]
    B --> C["Analyse et conclusion"]
```
<a id="sources-de-données"></a>
## Sources de données [↑](#sommaire)

| Source | Usage | Accès | Limite | Volume | Nb variables
|---|---|---|---|---|---|
| Columbia University | Détail des rencontres | [fichier csv (Julie)](https://full-stack-assets.s3.eu-west-3.amazonaws.com/M03-EDA/Speed+Dating+Data.csv) |  | 8 378 | 195 |

<a id="déroulement-du-script"></a>
## Déroulement du script [↑](#sommaire)

Tout le pipeline est exécuté depuis le notebook `BLOC 2 - Tinder.ipynb`, dans l'ordre ci-dessous.
1. Installation
2. Nettoyage & Normalisation
   - Chargement des données.
   - Compréhension des différentes données.
   - Nettoyage des données.
3. Statistiques générales
   - Statistiques globales.
   - Âge, origine ethnique et objectif.
4. Analyse variable match.
   - Part de décision à 'Oui'/ Taux de match par vague.
   - Matchs obtenus par participant et répartition.
   - Corrélations entre notes, appréciations et décision.
   - Corrélations entre similitude de profil et match.
5. Réponse aux questions
   - Question 1 : Quels sont les critères les moins désirables chez un partenaire ? Cela diffère-t-il selon le genre ?
   - Question 2 : Quelle importance les gens accordent-ils à l'attractivité par rapport à son impact réel ?
   - Question 3 : Les intérêts communs comptent-ils plus que la même origine raciale ?
   - Question 4 : Les gens peuvent-ils estimer correctement leur valeur perçue sur le marché des rencontres ?
   - Question 5 : Vaut-il mieux être le premier ou le dernier speed date de la soirée ?
6. Autres facteurs de contexte éventuels
   - Buts recherchés.
   - Décision à 'Oui' par tranche d'âge et genre.
7. Conclusions et recommandations

<a id="stockage"></a>
## Stockage [↑](#sommaire)

**`sources/Speed+Dating+Data.csv`** Fichier source résultant de l'étude

**`sources/Speed+Dating+Data+Key.doc`** Dictionnaire de définition des différentes colonnes du csv


<a id="résultats-obtenus"></a>
## Résultats obtenus [↑](#sommaire)
### Synthèse des réponses aux 5 questions

| Question | Réponse | 
|---|---|
| **Q1** Attributs les moins désirables | **L'ambition**, chez un partenaire masculin comme féminin. Suivi des **intérêts communs**.|
| **Q2** Attractivité : perçue vs réelle | Elle est **sous-estimée** par les gens eux-mêmes : critère n°1 du oui, bien au-delà de ce qu'ils déclarent. |
| **Q3** Intérêts communs vs origine | Les **intérêts communs ressentis** pèsent **fortement**. L'origine commune n'a pas d'effet moyen, mais compte nettement pour ceux qui disent y tenir. |
| **Q4** Estimer sa propre valeur | **Non** : surestimation sur tous les attributs, corrélation faible avec la note réelle (≤ 0,2). |
| **Q5** Premier ou dernier | Le **premier** rendez-vous est légèrement favorisé. |

### Recommandations pour Tinder

**1. Miser sur la première impression**  
L'attractivité est l'attribut ayant le plus d'impact sur la décision, aider les utilisateurs a sélectionner leur meilleure photo.

**2. Renforcer l'algorithme de matching avec les passions**  
Les intérêts communs ont un impact 3x plus fort que l'origine raciale. L'ajout systématique de « Tags » de centres d'intérêt et leur pondération dans l'algorithme permettrait d'améliorer significativement le taux de match.

**3. Miser sur la première impression**  
Le premier profil montré d'une session bénéficie d'un effet de primauté.

**4. Limiter le volume de profils par session**  
La fatigue décisionnelle se traduit par un déclin léger mais régulier du taux d'acceptation au fil de la soirée. Introduire une limite quotidienne de rencontres ou des pauses suggérées pourrait préserver la qualité des décisions et limiter ce phénomène d'évaluation dégradée.

**5. Travailler la perception de soi des utilisateurs**  
Le biais d'auto-complaisance (surestimation systématique) crée des attentes irréalistes et génère des frustrations. Des fonctionnalités de feedback anonymisé ou de calibration du profil pourraient aider les utilisateurs à mieux se positionner sur le marché.

<a id="structure-du-dépôt"></a>
## Structure du dépôt [↑](#sommaire)


```
CERTIF/CDSD/BLOC 2/02 - Projet Tinder/
├── .gitignore                                        liste d'exclusion pour git
├── BLOC 2 - Tinder.ipynb                             code Python (pipeline complet)
├── README.md                                         ce document
├── documentation/
│   └── BLOC 2 - Tinder.pdf                           version PDF du notebook
├── environnement/
│   ├── installer.py                                  installation des librairies
│   └── requirements.txt                              liste des librairies utilisées
└── images/
│   └── Tinder-Symbole.png                            logo Tinder
└── presentation/
│   ├── BLOC 2 - Presentation - Tinder Google Slide   raccourci présentation sous Google Slide
│   ├── BLOC 2 - Presentation - Tinder.pdf            pdf présentation
│   └── BLOC 2 - Presentation - Tinder.pptx           powerpoint présentation
└── sources/
    ├── dataset_speed_dating.csv                      données de l'étude nettoyées
    ├── Speed+Dating+Data+Key.doc                     dictionnaire
    └── Speed+Dating+Data.csv                         données de l'étude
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
git sparse-checkout set "CDSD/BLOC 2"
git checkout main
cd "CDSD/BLOC 2/02 - Projet Tinder"
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.



### Exécution

1. Ouvrir `BLOC 2 - Tinder.ipynb` dans Jupyter ou VS Code.
2. Exécuter les cellules dans l'ordre, de haut en bas.
3. Les sections du notebook suivent le déroulement décrit plus haut : nettoyage, normalisation, statistiques générales, analyse du match, réponses aux questions, analyse approfondie et conclusion.

<a id="conformité-au-rgpd"></a>
## Conformité au RGPD [↑](#sommaire)

Les données analysées intègrent des variables personnelles sensibles au sens du RGPD (origine raciale, âge, genre). Néanmoins, le jeu de données est préalablement pseudonymisé : chaque individu est identifié par un simple numéro (iid), sans nom ni information de contact.

L'exploitation de ces données se limite strictement à une finalité statistique et agrégée, excluant toute tentative de réidentification. Les attributs sensibles, comme l'origine raciale étudiée en Q3, sont exclusivement mobilisés pour répondre aux exigences de la recherche.

<a id="stack-technique"></a>
## Stack technique [↑](#sommaire)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-%23ffffff.svg?style=for-the-badge&logo=Matplotlib&logoColor=%23f47823)
![Seaborn](https://img.shields.io/badge/Seaborn-%233776AB.svg?style=for-the-badge&logo=seaborn&logoColor=white)

Librairies principales : `matplotlib.pyplot`



<a id="certification---présentation-du-projet"></a>
## Certification - Présentation du projet [↑](#sommaire)

**Projet de certification - Bloc #2**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc 2 - Analyse exploratoire, descriptive et inférentielle de données** du certificat de **Concepteur Développeur en Science des Données**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)

- La présentation : <a href="https://docs.google.com/presentation/d/1Vq1KyoKZnWYC_7Sn420Leqvg8NfwCUYpqFR2FjrA3YU/present" target="_blank"> BLOC 2 - Tinder (Google Slides) </a> ou 
[BLOC 2 - Tinder (PowerPoint)](./presentation/BLOC%202%20-%20Presentation%20-%20Tinder.pptx)
ou 
[BLOC 2 - Tinder (Pdf)](./presentation/BLOC%202%20-%20Presentation%20-%20Tinder.pdf)
- Le notebook : [BLOC 2 - Tinder (Jupyter)](./BLOC%202%20-%20Tinder.ipynb) ou [BLOC 2 - Tinder (Pdf)](./documentation/BLOC%202%20-%20Tinder.pdf)

