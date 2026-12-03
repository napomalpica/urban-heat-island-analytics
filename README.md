# Urban Heat Island (UHI) Analytics & Observatory

*Read in [English](#english) · Leer en [Español](#español)*

![Paris UHI Summer Vulnerability & Vegetation Cooling](assets/paris_uhi_vulnerability_overview.png)

---

<a id="english"></a>

## English

End-to-end geospatial workflow to extract, process, and visualize **Urban Heat Islands (UHI)** and population heat exposure using multi-sensor satellite imagery and spatial demographic data.

Although the primary case study covers the **20 *arrondissements* of Paris (1er to 20ème)** from **2016 to 2026**, the pipeline and web observatory are region-agnostic and can be replicated for any city.

### Key Results (Paris, 2016–2026)

Computed directly from [`etapa_2_observatorio/uhi_timeseries_master.csv`](etapa_2_observatorio/uhi_timeseries_master.csv) using [`scripts/generate_figures.py`](scripts/generate_figures.py):

- **Vegetation cooling effect:** Across the 20 *arrondissements* in summer (Jun–Aug), mean Land Surface Temperature (LST) and Sentinel-2 NDVI show a negative correlation (**r = -0.53**).
- **Lowest thermal vulnerability:** The **12ème** (Bois de Vincennes: mean summer NDVI `0.47`, LST `26.2 °C`, UVI `50.8`) and **16ème** (Bois de Boulogne: NDVI `0.44`, LST `26.1 °C`, UVI `54.7`) register the lowest UVI scores.
- **Highest thermal vulnerability:** The **15ème** (LST `29.7 °C`, UVI `73.8`), **18ème** (UVI `72.1`), and **11ème** (NDVI `0.15`, LST `29.3 °C`, UVI `70.4`) combine high summer surface temperatures, limited vegetation cover, and dense resident populations.

![Paris Monthly Mean LST Seasonal Matrix](assets/paris_uhi_seasonal_matrix.png)

### Power BI Integration (Preliminary Version)

Preliminary Power BI dashboard prototype (*Observatoire du Climat Urbain de Paris*) connected to the Stage 1 time-series output (`uhi_timeseries_master.csv`), combining KPI cards, choropleth mapping by *arrondissement*, seasonal filters, and scatter analyses:

![Power BI Dashboard — Preliminary Version](assets/paris_uhi_powerbi_preliminary.png)

### Repository Architecture & Structure

The project is organized into two complementary stages:

```text
urban-heat-island-analytics/
├── uhi_data_pipeline.ipynb           # Stage 1: Cloud ETL & time-series generation (Python + GEE)
├── etapa_2_observatorio/
│   ├── app.py                        # Stage 2: Interactive Streamlit + Folium + GEE web observatory (ES/FR/EN)
│   ├── uhi_timeseries_master.csv     # Consolidated district-level time series (2016–2026)
│   ├── requirements.txt              # Python dependencies for Stage 2
│   └── README.md                     # Stage 2 quickstart guide
├── scripts/
│   └── generate_figures.py           # Reproducible script generating the README figures
├── assets/
│   ├── paris_uhi_vulnerability_overview.png
│   ├── paris_uhi_seasonal_matrix.png
│   └── paris_uhi_powerbi_preliminary.png
├── .gitignore
├── LICENSE
└── README.md
```

- **Stage 1 (`uhi_data_pipeline.ipynb`) — Cloud ETL & Data Pipeline:** Python notebook connected to Google Earth Engine that applies cloud masking, aggregates satellite collections (Landsat 8/9, Sentinel-2, ERA5-Land, and WorldPop) across municipal polygons, and exports the master time-series dataset (`uhi_timeseries_master.csv`) for statistical analysis, Power BI dashboards, or the Stage 2 observatory.
- **Stage 2 (`etapa_2_observatorio/`) — Interactive Pixel & Vector Web Observatory:** Web application built with Streamlit, Folium, and Plotly with an integrated trilingual interface (French, English, Spanish). It connects to Google Earth Engine to render 30 m thermal pixels over street networks and building footprints, combined with administrative boundaries, multi-year charts, and downloadable CSV tables.

### Indicators Guide

| Indicator | Resolution / Scale | Source | Description |
| :--- | :--- | :--- | :--- |
| **Land Surface Temperature (LST, °C)** | 30 m | Landsat 8/9 (`ST_B10`) | Radiative heat emitted by roofs, roads, and ground surfaces under solar radiation (distinct from shaded air temperature). |
| **Vegetation Index (NDVI)** | 10 m (`-1` to `+1`) | Sentinel-2 MSI (`B8`, `B4`) | Density and vigor of vegetation cover. Values near `0` indicate impervious surfaces (stone, asphalt); values `> 0.40` indicate wooded parks. |
| **Demographic Exposure** | District level | WorldPop | Permanent resident population per district, distinguishing hot industrial zones from densely populated residential neighborhoods. |
| **Urban Vulnerability Index (UVI)** | `0` to `100` pts | Composite | Priority index combining surface heat (50%), vegetation deficit `1 - NDVI` (30%), and resident population (20%). |

### Running Stage 2 Locally

1. Clone the repository and enter the Stage 2 directory:
   ```bash
   git clone https://github.com/napomalpica/urban-heat-island-analytics.git
   cd urban-heat-island-analytics/etapa_2_observatorio
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. **Google Earth Engine credentials:** Create a Google Cloud Service Account with Earth Engine access and download its JSON private key as `gee_credentials.json` inside `etapa_2_observatorio/` (this file is excluded by `.gitignore`). The application automatically reads `client_email` and `project_id` from the JSON key (or from `st.secrets["gee_service_account"]` when deployed on Streamlit Cloud, or via `GEE_SERVICE_ACCOUNT` / `GEE_PROJECT_ID` environment variables).

4. Launch the application:
   ```bash
   streamlit run app.py
   ```

### Adapting the Workflow to Another City

1. **Generate the dataset (Stage 1):** Run `uhi_data_pipeline.ipynb` replacing the study area polygons with the administrative boundaries (districts, wards, or municipalities) of your target city to export a new `uhi_timeseries_master.csv`.
2. **Update the observatory (Stage 2):** In `etapa_2_observatorio/app.py`, update the default map center coordinates (currently Paris `[48.8566, 2.3522]`) and replace the GeoJSON source in `load_paris_geojson()` with your target city's administrative boundaries.

---

<a id="español"></a>

## Español

Flujo de trabajo geoespacial completo para extraer, procesar y visualizar el fenómeno de **Isla de Calor Urbana (UHI)** y la exposición térmica de la población a partir de imágenes satelitales multisensor y datos demográficos espaciales.

Aunque el caso de estudio principal cubre los **20 *arrondissements* de París (1er al 20ème)** entre **2016 y 2026**, la arquitectura del pipeline y del observatorio es agnóstica a la región y puede replicarse en cualquier ciudad.

### Resultados Principales (París, 2016–2026)

Calculados directamente sobre [`etapa_2_observatorio/uhi_timeseries_master.csv`](etapa_2_observatorio/uhi_timeseries_master.csv) mediante [`scripts/generate_figures.py`](scripts/generate_figures.py):

- **Efecto de enfriamiento vegetal:** En verano (jun–ago), la temperatura superficial media (LST) y el NDVI de Sentinel-2 presentan una correlación negativa entre los 20 *arrondissements* (**r = -0.53**).
- **Menor vulnerabilidad térmica:** El **12ème** (Bois de Vincennes: NDVI medio de verano `0.47`, LST `26.2 °C`, UVI `50.8`) y el **16ème** (Bois de Boulogne: NDVI `0.44`, LST `26.1 °C`, UVI `54.7`) registran los valores más bajos de UVI.
- **Mayor vulnerabilidad térmica:** El **15ème** (LST `29.7 °C`, UVI `73.8`), el **18ème** (UVI `72.1`) y el **11ème** (NDVI `0.15`, LST `29.3 °C`, UVI `70.4`) combinan altas temperaturas superficiales estivales, baja cobertura vegetal y elevada densidad de población residente.

### Integración en Power BI (Versión Preliminar)

Prototipo preliminar de tablero en Power BI (*Observatoire du Climat Urbain de Paris*) conectado a la serie temporal exportada en la Etapa 1 (`uhi_timeseries_master.csv`), integrando tarjetas KPI, cartografía por *arrondissement*, filtros estacionales y gráficos de dispersión (ver figura en la sección superior).

### Arquitectura y Estructura del Repositorio

El proyecto se organiza en dos etapas complementarias:

```text
urban-heat-island-analytics/
├── uhi_data_pipeline.ipynb           # Etapa 1: ETL en la nube y generación de serie temporal (Python + GEE)
├── etapa_2_observatorio/
│   ├── app.py                        # Etapa 2: Observatorio web interactivo en Streamlit + Folium + GEE (ES/FR/EN)
│   ├── uhi_timeseries_master.csv     # Serie temporal consolidada por distrito (2016–2026)
│   ├── requirements.txt              # Dependencias de Python para la Etapa 2
│   └── README.md                     # Guía rápida de la Etapa 2
├── scripts/
│   └── generate_figures.py           # Script reproducible para generar las figuras del README
├── assets/
│   ├── paris_uhi_vulnerability_overview.png
│   ├── paris_uhi_seasonal_matrix.png
│   └── paris_uhi_powerbi_preliminary.png
├── .gitignore
├── LICENSE
└── README.md
```

- **Etapa 1 (`uhi_data_pipeline.ipynb`) — Extracción y procesamiento de datos:** Notebook en Python conectado a Google Earth Engine que filtra nubosidad, agrega colecciones satelitales (Landsat 8/9, Sentinel-2, ERA5-Land y WorldPop) sobre polígonos municipales y exporta la serie histórica consolidada (`uhi_timeseries_master.csv`) para análisis estadístico, tableros en Power BI o el observatorio web.
- **Etapa 2 (`etapa_2_observatorio/`) — Visor cartográfico web interactivo:** Aplicación desarrollada en Streamlit, Folium y Plotly con interfaz trilingüe (español, francés e inglés). Conecta con Google Earth Engine para representar píxeles térmicos de 30 m sobre calles y edificios, integrando límites administrativos, gráficos multianuales y tablas descargables en CSV.

### Guía de Indicadores

| Indicador | Resolución / Escala | Fuente | Descripción |
| :--- | :--- | :--- | :--- |
| **Temperatura de Superficie (LST, °C)** | 30 m | Landsat 8/9 (`ST_B10`) | Calor radiante emitido por tejados, asfalto y suelo bajo radiación solar (distinto de la temperatura del aire a la sombra). |
| **Índice de Vegetación (NDVI)** | 10 m (`-1` a `+1`) | Sentinel-2 MSI (`B8`, `B4`) | Densidad y vigor de la cobertura vegetal. Valores cercanos a `0` corresponden a asfalto o piedra; valores `> 0.40` indican parques arbolados. |
| **Exposición Demográfica** | Nivel distrital | WorldPop | Población residente permanente por distrito, para diferenciar zonas industriales cálidas sin habitantes de barrios residenciales densos. |
| **Índice de Vulnerabilidad Urbana (UVI)** | `0` a `100` pts | Compuesto | Indicador de prioridad que combina temperatura superficial (50%), déficit vegetal `1 - NDVI` (30%) y población residente (20%). |

### Ejecución Local de la Etapa 2

1. Clona el repositorio y accede a la carpeta de la Etapa 2:
   ```bash
   git clone https://github.com/napomalpica/urban-heat-island-analytics.git
   cd urban-heat-island-analytics/etapa_2_observatorio
   ```

2. Instala las dependencias de Python:
   ```bash
   pip install -r requirements.txt
   ```

3. **Credenciales de Google Earth Engine:** Crea una cuenta de servicio (*Service Account*) en Google Cloud con permisos de Earth Engine y guarda su clave privada JSON como `gee_credentials.json` dentro de `etapa_2_observatorio/` (archivo ignorado en `.gitignore`). La aplicación lee automáticamente `client_email` y `project_id` desde el JSON (o desde `st.secrets["gee_service_account"]` en Streamlit Cloud, o mediante las variables de entorno `GEE_SERVICE_ACCOUNT` y `GEE_PROJECT_ID`).

4. Inicia la aplicación:
   ```bash
   streamlit run app.py
   ```

### Cómo Adaptar el Proyecto a Otra Ciudad

1. **Generar los datos (Etapa 1):** Ejecuta `uhi_data_pipeline.ipynb` reemplazando la geometría de estudio por los polígonos administrativos (barrios, distritos o comunas) de la nueva ciudad para exportar su `uhi_timeseries_master.csv`.
2. **Actualizar el visor (Etapa 2):** En `etapa_2_observatorio/app.py`, cambia las coordenadas centrales (actualmente París `[48.8566, 2.3522]`) y reemplaza la fuente GeoJSON en `load_paris_geojson()` por los límites administrativos correspondientes.

---

## Scientific References & Data Sources / Referencias Científicas y Fuentes de Datos

- **Land Surface Temperature (LST):** U.S. Geological Survey (USGS) & NASA — *Landsat 8/9 OLI/TIRS Collection 2 Level-2 Science Products (`ST_B10`, 30 m)*. Calibration formula: `LST (°C) = (ST_B10 * 0.00341802 + 149.0) - 273.15`. https://doi.org/10.5066/P9OGBGM6
- **Surface Reflectance & Vegetation (NDVI):** European Space Agency (ESA) / Copernicus — *Sentinel-2 MSI Level-2A (Bands B8 NIR and B4 Red, 10 m)*. https://dataspace.copernicus.eu/
- **Climate Reanalysis:** ECMWF — *ERA5-Land Hourly and Monthly Data*. https://cds.climate.copernicus.eu/
- **Spatial Demography:** Tatem, A. J. (2017). *WorldPop, open data for spatial demography*. Scientific Data, 4, 170004. https://www.worldpop.org/
- **Municipal Boundaries:** Mairie de Paris — *Open Data Paris (Arrondissements 1er au 20ème)*. https://opendata.paris.fr/
- **Reference Literature:**
  - Oke, T. R. (1982). *The energetic basis of the urban heat island*. Quarterly Journal of the Royal Meteorological Society, 108(455), 1–24.
  - Atelier Parisien d'Urbanisme — APUR (2023). *Les îlots de chaleur urbains à Paris : diagnostic et adaptation climatique*.
  - Gorelick, N., et al. (2017). *Google Earth Engine: Planetary-scale geospatial analysis for everyone*. Remote Sensing of Environment, 202, 18–27.
