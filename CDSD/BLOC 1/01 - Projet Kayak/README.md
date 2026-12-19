<div align="center">
  
  <img src="images\kayak-vector-logo.png" width="250">

  <h1>Plan your trip with Kayak</h1>


</div>
<p align="center">
  Pipeline de données : météo + hôtels pour identifier les meilleures destinations en France sur la semaine à venir.
</p>

---

## Sommaire

1. [But du projet](#but-du-projet)
2. [Architecture du pipeline](#architecture-du-pipeline)
3. [Sources de données](#sources-de-données)
4. [Déroulement du script](#déroulement-du-script)
5. [Score de voyage](#score-de-voyage)
6. [Stockage](#stockage)
7. [Visualisations](#visualisations)
8. [Résultats obtenus](#résultats-obtenus)
9. [Structure du dépôt](#structure-du-dépôt)
10. [Installation et exécution](#installation-et-exécution)
11. [Conformité au RGPD](#conformité-au-rgpd)
12. [Limites et perspectives](#limites-et-perspectives)
13. [Stack technique](#stack-technique)
14. [Certification / Présentation](#certification---présentation-du-projet)

---

<a id="but-du-projet"></a>
## But du projet [↑](#sommaire)
L'équipe marketing de Kayak souhaite un outil permettant d'obtenir facilement les **5 meilleures destinations** de France pour la semaine à venir, en fonction de la météo, et de présenter les **20 meilleurs hôtels** (4 par destination) pour ces destinations.

Il n'existe aucune source de données toute prête : tout le jeu de données est donc **construit de bout en bout** :

1. établir une liste des 35 destinations de référence ;
2. récupérer leurs coordonnées GPS ;
3. récupérer les prévisions météo détaillées ;
4. calculer un score météo et en déduire le top 5 ;
5. scraper les hôtels de ces 5 destinations ;
6. stocker les données brutes dans un data lake, puis les données nettoyées dans un data warehouse ;
7. représenter le tout sur des cartes interactives.

> 💡 **REMARQUES IMPORTANTES :**  
> 
> Le powerpoint de présentation a été réalisé pour une période de recherche des meilleures destinations du **30/10/2026 au 06/11/2026**  
> Comme le pipeline est rejouable et s'appuie sur des prévisions météo mises à jour régulièrement, les résultats du notebook peuvent différer de ceux de la présentation.



<a id="architecture-du-pipeline"></a>
## Architecture du pipeline [↑](#sommaire)

```mermaid
flowchart TD
    A["Top 35 destinations<br/>one-week-in.com<br/><i>Selenium</i>"] --> B["Géocodage<br/>Nominatim / OpenStreetMap"]
    B --> C["Prévisions météo 8 jours<br/>OpenWeatherMap One Call 3.0"]
    C --> D["Score météo par jour<br/>puis moyenne par destination"]
    D --> E["Top 5 destinations"]
    E --> F["Scraping hôtels<br/>Booking.com<br/><i>Selenium + BeautifulSoup</i>"]
    F --> G[("Data Lake<br/>AWS S3<br/>JSON + CSV bruts")]
    C --> G
    G --> H["ETL<br/>extraction, transformation"]
    H --> I[("Data Warehouse<br/>AWS RDS PostgreSQL")]
    I --> J["Visualisation<br/>cartes Folium"]
```
<a id="sources-de-données"></a>
## Sources de données [↑](#sommaire)

| Source | Usage | Accès | Limite | Volume | Nb variables |
|---|---|---|---|---|---|
| [One-Week-In](https://one-week-in.com/35-cities-to-visit-in-france/) | Liste des 35 destinations préférées en France | Scraping Selenium | | 47 | 1 |
| [Nominatim (OpenStreetMap)](https://nominatim.org/) | Coordonnées GPS des destinations | API gratuite | 1 requête / seconde | 35 | 3 |
| [OpenWeatherMap](https://openweathermap.org/appid) | Prévisions météo détaillées sur 8 jours (aujourd'hui + 7) | API One Call 3.0 | 1 000 requêtes / jour (offre gratuite) | 280 | 28 |
| [Booking.com](https://www.booking.com) | Hôtels : nom, adresse, note, nombre d'avis, description, image, lien, GPS | Scraping Selenium + BeautifulSoup | Protections anti-robot | 20 | 10 |

<a id="déroulement-du-script"></a>
## Déroulement du script [↑](#sommaire)

Tout le pipeline est exécuté depuis le notebook `BLOC 1 - Kayak.ipynb`, dans l'ordre ci-dessous.

### 1. Installation
- Installation des bibliothèques externes
- Import des différents modules

### 2. Liste des 35 destinations

- Selenium (Firefox) ouvre la page "https://one-week-in.com/35-cities-to-visit-in-france/", supprime les pop-ups et bandeaux cookies par injection JavaScript, puis récupère toutes les balises `<h2>`.
- Le résultat brut contient des lignes parasites (titres de sections, articles liés, « 9 RESPONSES »). Un nettoyage pandas ne garde que les lignes commençant par un chiffre, extrait le **rang** (1 à 35), retire les commentaires (« Avignon (my favorite!) ») et corrige les fautes (« Nimmes » devient « Nîmes »).
- Export brut : `export_json/top35destinations.json`.

### 3. Coordonnées GPS

- Pour chaque destination, appel à l'API Nominatim (`"<destination>, France"`, `limit=1`).
- Une **pause de 1,2 seconde** entre chaque appel respecte la limite du service.
- Contrôle qualité : vérification qu'aucune latitude ou longitude n'est manquante.

### 4. Données météo

- Appel de l'API **OpenWeatherMap One Call 3.0** (unités métriques, langue française) pour chaque destination, avec contrôle préalable de la validité de la clé API.
- Données conservées par jour : description, taux d'ensoleillement (100 moins la couverture nuageuse), humidité, indice UV, cumul de précipitations, alertes météo, et pour **matin / après-midi / soir** : température, température ressentie, vitesse du vent, rafales, direction, probabilité de pluie.
- Les valeurs sont **arrondies** (0,5 °C pour les températures, tranches de 5 pour les vitesses et pourcentages) et les directions du vent converties en points cardinaux.
- Export brut : `export_json/donnees_meteo.json`, transformé ensuite en DataFrame `df_meteo` (35 destinations × 8 jours = **280 lignes**).

### 5. Score météo et top 5

Voir [Score de voyage](#score-de-voyage). Le score journalier est calculé pour chaque ligne de `df_meteo`, puis moyenné par destination. Les 5 destinations au meilleur score moyen forment le **top 5** (départage à égalité par le rang d'origine).

### 6. Scraping des hôtels

- Pour chaque destination du top 5, Selenium ouvre une page de résultats Booking.com (dates = période de prévision météo, 2 adultes, 1 chambre, tri par note et prix).
- Les pop-ups sont supprimés par JavaScript, puis les liens des **4 premiers hôtels** sont collectés.
- Chaque fiche hôtel est ouverte et analysée avec BeautifulSoup : les données structurées (balise JSON-LD `application/ld+json`) fournissent nom, adresse, description, note, nombre d'avis, image et URL ; les **coordonnées GPS** viennent de l'attribut `data-atlas-latlng`.
- Des temporisations (pauses aléatoires de 3 à 5 secondes) limitent le risque de blocage.
- Export brut : `export_json/df_top_5_hotels.json`. Total : **5 destinations × 4 hôtels = 20 hôtels**.

### 7. Data lake (AWS S3)

Création du bucket s'il n'existe pas, puis envoi :
- des fichiers JSON bruts dans le répertoire `json/` ;
- des DataFrames (`df_meteo`, `df_top35destinations_score`, `df_top_5`, `df_top_5_hotels`) au format CSV dans le répertoire `dataframes/`.

### 8. ETL vers le data warehouse (AWS RDS)

- **Extract** : lecture depuis S3 des JSON météo (aplatis avec `json_normalize`) et des CSV.
- **Transform** : renommage des colonnes (`AM_`, `PM_`, `Soir_`), harmonisation des noms (`Rang_top_35`, `Score_moyen`, `Latitude`, `Longitude`), ajout du `Rang_score` pour le top 5, remplacement des valeurs manquantes des hôtels par « Inconnu ».
- **Load** : création (si besoin) de l'instance RDS PostgreSQL via `boto3`, création de la base, puis injection des tables avec SQLAlchemy.

| Table | Contenu | Lignes |
|---|---|---|
| `detail_meteo` | Météo détaillée par destination et par jour, avec score journalier | 280 |
| `top_35_avec_score_moyen` | Les 35 destinations, coordonnées, score moyen, période | 35 |
| `top_5` | Les 5 meilleures destinations classées par score | 5 |
| `top_5_hotels` | Les 4 hôtels de chaque destination du top 5 | 20 |

### 9. Cartes

Voir [Visualisations](#visualisations).

<a id="score-de-voyage"></a>
## Score de voyage [↑](#sommaire)

Chaque destination reçoit, pour chaque jour, un score sur 10 combinant cinq critères. Les valeurs qui varient dans la journée (température, vent, pluie) sont moyennées avec une pondération **25 % matin / 50 % après-midi / 25 % soir**.

| Critère | Poids | Règle de calcul |
|---|---|---|
| **Ensoleillement et UV** | 30 % | Taux d'ensoleillement ramené sur 10, avec malus selon l'indice UV (0 à 2 : -0,5 ; 3 à 7 : 0 ; 8 à 10 : -1,5 ; plus de 10 : -3) |
| **Température** | 25 % | Moyenne pondérée 80 % ressenti + 20 % température réelle, convertie en note par tranches (maximum de 10 points entre 21 et 23 °C, nul sous 5 °C et au-delà de 39 °C) |
| **Pluie et humidité** | 20 % | 10 moins la combinaison (probabilité de pluie + cumul prévu, plafonné à 10 mm), avec bonus / malus d'humidité (moins de 50 % : +1 ; 70 à 85 % : -1 ; 85 % et plus : -2) |
| **Alertes météo** | 15 % | 10 sans alerte, 8 jaune, 3 orange, 0 rouge |
| **Vent** | 10 % | 10 jusqu'à 15 km/h, puis -0,2 point par km/h au-dessus ; malus supplémentaire si rafales de 50 km/h et plus ; note nulle au-delà de 80 km/h |

Le **score de la destination** est la moyenne de ses scores journaliers sur la période.

<a id="stockage"></a>
## Stockage [↑](#sommaire)

- **Data lake (AWS S3)** : données brutes et intermédiaires conservées telles quelles (JSON des sources, CSV des DataFrames), pour pouvoir rejouer les transformations.
- **Data warehouse (AWS RDS, PostgreSQL)** : données nettoyées, structurées en 4 tables prêtes à être interrogées en SQL par l'équipe marketing.

<a id="visualisations"></a>
## Visualisations [↑](#sommaire)

Les cartes sont générées avec **Folium** (OpenStreetMap) :

- **Carte globale** des 20 hôtels du top 5 : un marqueur par hôtel, une couleur par destination, légende des villes.
- **Une carte par destination** (zoom automatique sur les 4 hôtels).
- Au survol : nom de l'hôtel. Au clic : photo, note sur 10, description, adresse et bouton vers la fiche Booking.com.

Les cartes interactives ne s'affichent pas dans GitHub : une version PDF du notebook est fournie dans `documentation/`.

<a id="résultats-obtenus"></a>
## Résultats obtenus [↑](#sommaire)

Période analysée : **30/10/2026 au 06/11/2026**.

| Rang | Destination | Score météo moyen |
|---|---|---|
| 1 | Biarritz | 6,8 |
| 2 | Bayonne | 6,8 |
| 3 | La Rochelle | 6,8 |
| 4 | Uzès | 6,5 |
| 5 | Le Havre | 6,4 |

<a id="structure-du-dépôt"></a>
## Structure du dépôt [↑](#sommaire)


```
CERTIF/CDSD/BLOC 1/01 - Projet Kayak/
├── .gitignore                                      liste d'exclusion pour git
├── BLOC 1 - Kayak.ipynb                            code Python (pipeline complet)
├── README.md                                       ce document
├── config/                                         clés API, environnement
│   ├── aws.env                                     identifiants AWS et nom du bucket
│   ├── openweather.env                             clé API OpenWeatherMap (One Call 3.0)
│   └── rds_config.json                             configuration AWS RDS
├── documentation/
│   └── BLOC 1 - Kayak.pdf                          version PDF pour visualiser les cartes
├── environnement/
│   ├── installer.py                                installation des librairies
│   └── requirements.txt                            liste des librairies utilisées
├── export_json/                                    exports de données brutes
│   ├── donnees_meteo.json                          météo des 8 jours pour chaque destination
│   ├── df_top_5_hotels.json                        hôtels du top 5
│   └── top35destinations.json                      liste des 35 destinations préférées
└── images/
│   └── kayak-vector-logo.png                       logo Kayak
└── presentation/
    ├── BLOC 1 - Kayak - Carte interactive.mp4      video démo
    ├── BLOC 1 - Presentation - Kayak Google Slide  raccourci présentation sous Google Slide
    ├── BLOC 1 - Presentation - Kayak.pdf           pdf présentation
    └── BLOC 1 - Presentation - Kayak.pptx          powerpoint présentation

```

<a id="installation-et-exécution"></a>
## Installation et exécution [↑](#sommaire)

### Prérequis

- Python 3.11
- Navigateur **Firefox** installé (Selenium pilote Firefox)
- Un compte **OpenWeatherMap** avec accès à l'API One Call 3.0
- Un compte **AWS** avec droits sur S3, RDS et EC2 (lecture des VPC et sous-réseaux)

### Installation

```bash
git clone --filter=blob:none --no-checkout https://github.com/David62690/CERTIF.git
cd CERTIF
git sparse-checkout init --cone
git sparse-checkout set "CDSD/BLOC 1/01 - Projet Kayak"
git checkout main
cd "CDSD/BLOC 1/01 - Projet Kayak"
pip install -r environnement/requirements.txt
```

Dans le notebook, la première cellule met à jour `pip` puis exécute `environnement/installer.py`, qui installe et vérifie les librairies.

### Configuration des clés

Créer le dossier `config/` (exclu de git via `.gitignore`) avec les trois fichiers suivants :

**`config/openweather.env`**
```
OPENWEATHER_API_KEY=votre_cle
```

**`config/aws.env`**
```
AWS_ACCESS_KEY_ID=votre_cle
AWS_SECRET_ACCESS_KEY=votre_secret
AWS_REGION=eu-west-3
S3_BUCKET_NAME=nom-de-votre-bucket
```

**`config/rds_config.json`**
```json
{
  "infrastructure": {
    "DBInstanceIdentifier": "instance-kayak-top5",
    "AllocatedStorage": 20,
    "DBInstanceClass": "db.t3.micro",
    "Engine": "postgres",
    "PubliclyAccessible": true,
    "VpcSecurityGroupIds": ["sg-xxxxxxxx"]
  },
  "credentials": {
    "MasterUsername": "utilisateur",
    "MasterUserPassword": "mot_de_passe",
    "Port": 5432
  },
  "database": {
    "DefaultDB": "postgres",
    "NewDatabaseName": "kayak"
  }
}
```

### Exécution

1. Ouvrir `BLOC 1 - Kayak.ipynb` dans Jupyter ou VS Code.
2. Exécuter les cellules dans l'ordre, de haut en bas.
3. Les sections du notebook suivent le déroulement décrit plus haut : destinations, GPS, météo, hôtels, S3, ETL, RDS, cartes.

> **Attention :** l'offre gratuite OpenWeatherMap est limitée à 1 000 requêtes par jour. Une exécution complète en consomme environ 35. La création d'une instance RDS peut prendre 5 à 10 minutes et génère des coûts AWS : pensez à l'arrêter ou la supprimer après usage.

<a id="conformité-au-rgpd"></a>
## Conformité au RGPD [↑](#sommaire)

Le projet ne collecte **aucune donnée personnelle** de personne physique. Les données sont publiques et non nominatives (villes, météo, fiches d'établissements). Principes appliqués :

- minimisation des champs collectés ;
- protection des clés et identifiants via des fichiers `.env` / `.json` non versionnés ;
- cadences d'appel raisonnables (pauses entre les requêtes) ;
- accès restreint à l'infrastructure de stockage.

<a id="limites-et-perspectives"></a>
## Limites et perspectives [↑](#sommaire)

**Limites**

- Le scraping dépend de la structure de Booking.com et de ses protections anti-robot : le nombre d'hôtels récupérés par ville est volontairement limité à 4.
- Les hôtels sont triés par note : certains affichent 10/10 avec un seul avis, ce qui n'est pas représentatif.
- Les pondérations du score météo sont des choix métier, non calibrés sur des préférences réelles de voyageurs.
- Certaines entrées de la liste source ne sont pas des villes précises (« Ariege », « Verdon Gorge »), ce qui rend leur géocodage approximatif.
- La période est identique pour toutes les destinations et le prix des hébergements n'est pas pris en compte.

**Perspectives**

- Filtrer sur un nombre minimum d'avis ou pondérer la note par le nombre de votants.
- Intégrer le prix et la disponibilité dans le classement des hôtels.
- Planifier l'exécution pour alimenter la base chaque semaine et conserver un historique.
- Rendre les pondérations du score paramétrables par l'équipe marketing.

<a id="stack-technique"></a>
## Stack technique [↑](#sommaire)

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-%23FF9900.svg?style=for-the-badge&logo=amazon-aws&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-%23316192.svg?style=for-the-badge&logo=postgresql&logoColor=white)
![Selenium](https://img.shields.io/badge/-selenium-%43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Folium](https://img.shields.io/badge/Folium-77B829?style=for-the-badge&logo=leaflet&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-005571?style=for-the-badge)

Librairies principales : `requests`, `boto3`, `sqlalchemy`, `psycopg2-binary`,  `python-dotenv`.



<a id="certification---présentation-du-projet"></a>
## Certification - Présentation du projet [↑](#sommaire)

**Projet de certification - Bloc #1**

- Ce projet fait partie des livrables obligatoires pour la validation du **Bloc #1 : Construire et gérer une infrastructure de données** du certificat de **Concepteur Développeur en Science des Données**.


**Présentation**
<br> (Ctrl+clic pour ouvrir dans un nouvel onglet)

- La présentation : <a href="https://docs.google.com/presentation/d/1jvK18ThwP4MC-HddolGNfY_j84PQ4HB5M4rIiQXaJB8/present" target="_blank"> BLOC 1 - Kayak (Google Slides) </a> ou 
[BLOC 1 - Kayak (PowerPoint)](./presentation/BLOC%201%20-%20Presentation%20-%20Kayak.pptx)
ou 
[BLOC 1 - Kayak (Pdf)](./presentation/BLOC%201%20-%20Presentation%20-%20Kayak.pdf)
- Le notebook : [BLOC 1 - Kayak (Jupyter)](./BLOC%201%20-%20Kayak.ipynb) ou [BLOC 1 - Kayak (Pdf)](./documentation/BLOC%201%20-%20Kayak.pdf)

> 💡 **REMARQUES IMPORTANTES :**  
> 
> Le powerpoint de présentation a été réalisé pour une période de recherche des meilleures destinations du **30/10/2026 au 06/11/2026**  
> Comme le pipeline est rejouable et s'appuie sur des prévisions météo mises à jour régulièrement, les résultats du notebook peuvent différer de ceux de la présentation.