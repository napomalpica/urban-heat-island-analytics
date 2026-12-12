# Îlots de chaleur urbains — Paris (2016–2026)

Chaîne de traitement Python / Google Earth Engine et observatoire web Streamlit pour mesurer les **îlots de chaleur urbains (ICU)** et l'exposition de la population à partir d'images satellites et de données démographiques.

Le cas d'étude porte sur les **20 arrondissements de Paris (2016–2026)**, mais le pipeline et l'application peuvent être repris pour n'importe quelle autre ville.

![Vulnérabilité thermique estivale et effet de la végétation à Paris](assets/paris_uhi_vulnerability_overview.png)

---

## Principaux résultats (Paris, 2016–2026)

Résultats calculés à partir de [`etapa_2_observatorio/uhi_timeseries_master.csv`](etapa_2_observatorio/uhi_timeseries_master.csv) avec [`scripts/generate_figures.py`](scripts/generate_figures.py) :

- **Rôle de la végétation :** en été (juin–août), la température de surface (LST) et le NDVI Sentinel-2 montrent une corrélation négative (**r = -0,53**) à l'échelle des 20 arrondissements.
- **Arrondissements les moins vulnérables :** le **12e** (bois de Vincennes : NDVI estival moyen `0,47`, LST `26,2 °C`, UVI `50,8`) et le **16e** (bois de Boulogne : NDVI `0,44`, LST `26,1 °C`, UVI `54,7`).
- **Arrondissements les plus exposés :** le **15e** (LST `29,7 °C`, UVI `73,8`), le **18e** (UVI `72,1`) et le **11e** (NDVI `0,15`, LST `29,3 °C`, UVI `70,4`), qui cumulent forte chaleur de surface, faible végétation et forte densité résidentielle.

![Température de surface moyenne mensuelle par arrondissement à Paris](assets/paris_uhi_seasonal_matrix.png)

---

## Tableau de bord Power BI (prototype)

Prototype connecté au fichier `uhi_timeseries_master.csv` (*Observatoire du Climat Urbain de Paris*) : indicateurs clés, carte par arrondissement, filtres saisonniers et nuages de points.

![Prototype Power BI — Observatoire du Climat Urbain de Paris](assets/paris_uhi_powerbi_preliminary.png)

---

## Indicateurs

| Indicateur | Résolution / Échelle | Source | Description |
| :--- | :--- | :--- | :--- |
| **Température de surface (LST, °C)** | 30 m | Landsat 8/9 (`ST_B10`) | Chaleur émise par les toits, la voirie et les sols sous rayonnement solaire (distincte de la température de l'air à l'ombre). |
| **Indice de végétation (NDVI)** | 10 m (`-1` à `+1`) | Sentinel-2 MSI (`B8`, `B4`) | Densité du couvert végétal. Proche de `0` pour les surfaces minérales ; supérieur à `0,40` pour les parcs boisés. |
| **Exposition démographique** | Arrondissement | WorldPop | Population résidente permanente, afin de distinguer les zones d'activité peu habitées des quartiers résidentiels denses. |
| **Indice de vulnérabilité (UVI)** | `0` à `100` | Composite | Indice de priorité combinant la LST (50 %), le déficit végétal `1 - NDVI` (30 %) et la population résidente (20 %). |

---

## Organisation du projet

Le dépôt est découpé en deux étapes :

- **Étape 1 (`uhi_data_pipeline.ipynb`) :** notebook Python connecté à Google Earth Engine. Il applique le masquage nuageux, agrège les séries Landsat 8/9, Sentinel-2, ERA5-Land et WorldPop sur les polygones d'arrondissements et exporte `uhi_timeseries_master.csv`.
- **Étape 2 (`etapa_2_observatorio/`) :** application Streamlit, Folium et Plotly (interface FR / EN / ES). Elle affiche les pixels thermiques à 30 m depuis Google Earth Engine avec les limites administratives, des graphiques pluriannuels et l'export CSV.

```text
urban-heat-island-analytics/
├── uhi_data_pipeline.ipynb               # Étape 1 : extraction et agrégation (Python + GEE)
├── etapa_2_observatorio/
│   ├── app.py                            # Étape 2 : observatoire web (Streamlit + Folium + GEE)
│   ├── uhi_timeseries_master.csv         # Série temporelle consolidée par arrondissement (2016–2026)
│   ├── requirements.txt                  # Dépendances Python
│   └── README.md                         # Guide rapide de l'étape 2
├── scripts/
│   └── generate_figures.py               # Script de génération des figures
├── assets/
│   ├── paris_uhi_vulnerability_overview.png
│   ├── paris_uhi_seasonal_matrix.png
│   └── paris_uhi_powerbi_preliminary.png
├── .gitignore
├── LICENSE
└── README.md
```

---

## Lancer l'observatoire en local

1. Cloner le dépôt et ouvrir le dossier de l'étape 2 :
   ```bash
   git clone https://github.com/napomalpica/urban-heat-island-analytics.git
   cd urban-heat-island-analytics/etapa_2_observatorio
   ```

2. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

3. **Authentification Google Earth Engine :** créer un compte de service (*Service Account*) sur Google Cloud avec accès à Earth Engine et enregistrer la clé JSON sous `etapa_2_observatorio/gee_credentials.json` (ignoré par Git). L'application lit aussi `st.secrets["gee_service_account"]` sur Streamlit Cloud, ou les variables d'environnement `GEE_SERVICE_ACCOUNT` et `GEE_PROJECT_ID`.

4. Démarrer l'application :
   ```bash
   streamlit run app.py
   ```

---

## Adapter le projet à une autre ville

1. **Données (étape 1) :** dans `uhi_data_pipeline.ipynb`, remplacer la géométrie d'étude par les découpages administratifs de votre ville pour générer un nouveau `uhi_timeseries_master.csv`.
2. **Observatoire (étape 2) :** dans `etapa_2_observatorio/app.py`, modifier les coordonnées de centrage (actuellement Paris `[48.8566, 2.3522]`) et remplacer la source GeoJSON dans `load_paris_geojson()`.

---

## Sources et références

- **Landsat 8/9 (LST) :** USGS & NASA — *Collection 2 Level-2 (`ST_B10`, 30 m)*. Calibration : `LST (°C) = (ST_B10 * 0.00341802 + 149.0) - 273.15`. https://doi.org/10.5066/P9OGBGM6
- **Sentinel-2 (NDVI) :** ESA / Copernicus — *MSI Level-2A (`B8` PIR, `B4` Rouge, 10 m)*. https://dataspace.copernicus.eu/
- **Réanalyse climatique :** ECMWF — *ERA5-Land*. https://cds.climate.copernicus.eu/
- **Démographie spatiale :** Tatem, A. J. (2017). *WorldPop, open data for spatial demography*. Scientific Data, 4, 170004. https://www.worldpop.org/
- **Limites administratives :** Ville de Paris — *Open Data Paris (Arrondissements 1er au 20e)*. https://opendata.paris.fr/
- **Bibliographie :**
  - Oke, T. R. (1982). *The energetic basis of the urban heat island*. Quarterly Journal of the Royal Meteorological Society, 108(455), 1–24.
  - Atelier Parisien d'Urbanisme — APUR (2023). *Les îlots de chaleur urbains à Paris : diagnostic et adaptation climatique*.
  - Gorelick, N. et al. (2017). *Google Earth Engine: Planetary-scale geospatial analysis for everyone*. Remote Sensing of Environment, 202, 18–27.
