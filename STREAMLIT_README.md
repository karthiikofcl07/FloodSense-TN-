# FloodSense-TN Streamlit Dashboard

This Streamlit interface is an additional client for the existing FloodSense-TN FastAPI backend. It does **not** replace the React frontend or duplicate the Sentinel-1, U-Net, MongoDB, river-data, RAG, or agent-pipeline services.

## 1. Install dependencies

From the project root, activate the project's virtual environment and install requirements:

```powershell
.venv\Scripts\activate
pip install -r requirements.txt
```

The project requirements already include Streamlit, Requests, Pandas and the backend's core libraries.

## 2. Configure the backend

Make sure the root `.env` contains the backend settings you have configured, including MongoDB settings. Satellite imagery uses the public Microsoft Planetary Computer STAC API; no Earth Engine account, project ID, or satellite API key is required. District boundary data must also be available:

```powershell
python scripts/download_tamil_nadu_boundaries.py
```

## 3. Start FastAPI (Terminal 1)

Run from the project root:

```powershell
uvicorn backend.app:app --host 127.0.0.1 --port 8000 --reload
```

Check that `http://127.0.0.1:8000/api/health` responds and open `http://127.0.0.1:8000/docs` for the API documentation.

## 4. Start Streamlit (Terminal 2)

Open another VS Code terminal, from the project root:

```powershell
streamlit run streamlit_dashboard.py
```

Streamlit will print a local URL, normally `http://localhost:8501`.

## 5. Dashboard pages

- **State Overview:** latest analyses and saved alerts across the districts.
- **District Analysis:** queue a district's existing Sentinel-1 + U-Net analysis, inspect its latest metrics and map, and run the existing four-agent workflow.
- **River Monitoring:** view river observations returned by the backend.
- **Alerts:** filter saved alerts by district and severity.
- **AI Assistant:** ask the backend RAG knowledge assistant questions.

## 6. Backend URL

The default API URL is `http://127.0.0.1:8000`. You can change it in the Streamlit sidebar, or set `FLOODSENSE_API_URL` before launching Streamlit:

```powershell
$env:FLOODSENSE_API_URL = "http://127.0.0.1:8000"
streamlit run streamlit_dashboard.py
```

## Notes

- Streamlit is a dashboard/client. FastAPI remains the source of truth for data and processing.
- A district appearing in the selector does not mean that district has already been analysed.
- River readings appear only when an authorised Tamil Nadu data feed or a saved backend snapshot is available.
- Planetary Computer access requires an internet connection; district GeoJSON, MongoDB, and model dependencies must be configured for satellite analysis.
- The supplied U-Net weights have not been validated for Tamil Nadu flood conditions; treat predictions as experimental until independently validated.
