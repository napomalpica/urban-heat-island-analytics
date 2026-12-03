# Stage 2 — Interactive UHI Web Observatory (`etapa_2_observatorio`)

*Read in [English](#english) · Leer en [Español](#español)*

---

<a id="english"></a>

## English

Interactive Streamlit + Folium web application displaying 30 m Landsat 8/9 Land Surface Temperature (LST) tiles from Google Earth Engine alongside district-level indicators (`uhi_timeseries_master.csv`) with a trilingual UI (**ES / FR / EN**).

### Quickstart

```bash
pip install -r requirements.txt
streamlit run app.py
```

Place your Google Earth Engine service account key at `etapa_2_observatorio/gee_credentials.json` (ignored by Git) or configure `st.secrets["gee_service_account"]` on Streamlit Cloud. For full documentation, methodology, and references, see the [root README](../README.md).

---

<a id="español"></a>

## Español

Aplicación web interactiva en Streamlit + Folium que renderiza píxeles térmicos (LST, 30 m) de Landsat 8/9 desde Google Earth Engine junto con indicadores distritales (`uhi_timeseries_master.csv`) e interfaz trilingüe (**ES / FR / EN**).

### Inicio rápido

```bash
pip install -r requirements.txt
streamlit run app.py
```

Guarda la clave JSON de tu cuenta de servicio de Google Earth Engine en `etapa_2_observatorio/gee_credentials.json` (excluido por Git) o configura `st.secrets["gee_service_account"]` en Streamlit Cloud. Para la documentación completa, metodología y referencias, consulta el [README principal](../README.md).
