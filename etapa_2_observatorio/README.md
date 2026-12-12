# Étape 2 — Observatoire web des îlots de chaleur (`etapa_2_observatorio`)

Application Streamlit + Folium qui affiche les pixels de température de surface (LST à 30 m, Landsat 8/9) depuis Google Earth Engine avec les séries par arrondissement (`uhi_timeseries_master.csv`). L'interface est disponible en français, anglais et espagnol.

## Lancement rapide

```bash
pip install -r requirements.txt
streamlit run app.py
```

Placez la clé JSON de votre compte de service Google Earth Engine dans `etapa_2_observatorio/gee_credentials.json` (ignoré par Git), ou configurez `st.secrets["gee_service_account"]` sur Streamlit Cloud.

Pour la méthodologie complète, les résultats et les références, consultez le [README principal](../README.md).
