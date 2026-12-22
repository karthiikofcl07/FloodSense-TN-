"""Compatibility entry point: run the current Streamlit dashboard.

Use: streamlit run streamlit_app.py
The dashboard talks to the FastAPI backend and does not initialize Google
Earth Engine.
"""
from streamlit_dashboard import *  # noqa: F401,F403
