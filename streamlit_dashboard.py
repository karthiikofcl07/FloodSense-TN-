"""Streamlit client for the existing FloodSense-TN FastAPI architecture.

This UI intentionally calls the existing backend endpoints; it does not duplicate
satellite processing, U-Net inference, MongoDB access, or agent orchestration.
"""
from __future__ import annotations

import os
import time
from datetime import datetime
from typing import Any

import pandas as pd
import requests
import streamlit as st

st.set_page_config(
    page_title="FloodSense TN | Flood Intelligence",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_BASE = os.getenv("FLOODSENSE_API_URL", "http://127.0.0.1:8000").rstrip("/")
API_PREFIX = f"{API_BASE}/api"
TIMEOUT = 25

# Restrained dashboard styling; all operational data comes from the FastAPI API.
st.markdown(
    """
    <style>
      .block-container {padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1500px;}
      [data-testid="stMetric"] {background:#101e2d;border:1px solid #23384c;padding:15px;border-radius:12px;}
      .hero {padding:22px 26px;border-radius:16px;background:linear-gradient(110deg,#10283b,#16465a);border:1px solid #2b5367;margin-bottom:18px;}
      .hero h1 {margin:0;color:#f4f8fb;font-size:2rem;}
      .hero p {color:#c2d6e2;margin:8px 0 0 0;}
      .muted {color:#8ea6b8;font-size:.88rem;}
      div.stButton > button {border-radius:9px;font-weight:600;}
    </style>
    """,
    unsafe_allow_html=True,
)


def api_request(method: str, path: str, *, params=None, payload=None, timeout=TIMEOUT):
    url = f"{API_PREFIX}{path}"
    try:
        response = requests.request(
            method, url, params=params, json=payload, timeout=timeout
        )
        if not response.ok:
            try:
                detail = response.json()
            except ValueError:
                detail = response.text[:500]
            raise RuntimeError(f"API {response.status_code}: {detail}")
        if response.headers.get("content-type", "").startswith("image/"):
            return response.content
        return response.json() if response.content else {}
    except requests.RequestException as exc:
        raise RuntimeError(
            f"Cannot reach FloodSense-TN API at {API_BASE}. Start the FastAPI backend first. Details: {exc}"
        ) from exc


def safe_float(value, default=0.0):
    try:
        return float(value if value is not None else default)
    except (TypeError, ValueError):
        return default


def fmt_date(value):
    if not value:
        return "—"
    try:
        return pd.to_datetime(value).strftime("%d %b %Y, %I:%M %p")
    except Exception:
        return str(value)


def load_districts():
    data = api_request("GET", "/districts")
    return [d["name"] if isinstance(d, dict) else str(d) for d in data.get("districts", [])]


@st.cache_data(ttl=45, show_spinner=False)
def cached_health():
    return api_request("GET", "/health", timeout=10)


def risk_color(level):
    return {"HIGH": "#ef4444", "MODERATE": "#f59e0b", "LOW": "#22c55e"}.get(str(level).upper(), "#94a3b8")


# Sidebar: connection, district, and navigation.
st.sidebar.markdown("## FLOODSENSE **TN**")
st.sidebar.caption("Tamil Nadu Flood Intelligence System")
st.sidebar.text_input("Backend API", value=API_BASE, key="api_base_input", help="FastAPI base URL")
if st.sidebar.button("Apply API URL", use_container_width=True):
    st.session_state["api_base_override"] = st.session_state.api_base_input.rstrip("/")
    st.rerun()
if st.session_state.get("api_base_override"):
    API_BASE = st.session_state.api_base_override
    API_PREFIX = f"{API_BASE}/api"

try:
    districts = load_districts()
except Exception as exc:
    districts = []
    st.sidebar.error(str(exc))

if not districts:
    districts = [
        "Ariyalur", "Chengalpattu", "Chennai", "Coimbatore", "Cuddalore", "Dharmapuri",
        "Dindigul", "Erode", "Kallakurichi", "Kancheepuram", "Kanniyakumari", "Karur",
        "Krishnagiri", "Madurai", "Mayiladuthurai", "Nagapattinam", "Namakkal", "Perambalur",
        "Pudukkottai", "Ramanathapuram", "Ranipet", "Salem", "Sivaganga", "Tenkasi",
        "Thanjavur", "Theni", "The Nilgiris", "Thoothukudi", "Tiruchirappalli", "Tirunelveli",
        "Tirupathur", "Tiruppur", "Tiruvallur", "Tiruvannamalai", "Tiruvarur", "Vellore",
        "Viluppuram", "Virudhunagar",
    ]

selected_district = st.sidebar.selectbox("Select district", districts, index=(districts.index("Chennai") if "Chennai" in districts else 0))
page = st.sidebar.radio(
    "Workspace",
    ["State Overview", "District Analysis", "River Monitoring", "Alerts", "AI Assistant"],
)
st.sidebar.markdown("---")
st.sidebar.caption("Data availability depends on configured backend integrations. No readings are fabricated by this dashboard.")

# Header
st.markdown(
    "<div class='hero'><h1>FloodSense TN</h1><p>Statewide flood monitoring · Sentinel-1 SAR · U-Net segmentation · River intelligence · Disaster response</p></div>",
    unsafe_allow_html=True,
)

# Backend status strip
health = None
try:
    health = cached_health()
    h1, h2, h3, h4 = st.columns(4)
    h1.metric("API", str(health.get("status", "unknown")).upper())
    h2.metric("MongoDB", "Connected" if health.get("mongo") else "Unavailable")
    gee = health.get("satellite") or health.get("gee")
    h3.metric("Satellite API", "Configured" if (isinstance(health.get("satellite"), dict) and health["satellite"].get("ready")) else "Check status")
    model = health.get("model")
    h4.metric("U-Net model", "Ready" if model in (True, "ready", "ok") or (isinstance(model, dict) and model.get("loaded")) else "Check status")
except Exception as exc:
    st.warning(f"Backend connection unavailable: {exc}")

if page == "State Overview":
    st.subheader("Tamil Nadu statewide overview")
    left, right = st.columns([1, 1])
    with left:
        st.markdown("#### Latest district analyses")
        try:
            data = api_request("GET", "/analysis", params={"limit": 200})
            rows = data.get("analyses", [])
            if rows:
                df = pd.DataFrame(rows)
                display_cols = [c for c in ["district", "risk_level", "risk_score", "flood_pct_current", "affected_area_km2", "created_at"] if c in df.columns]
                if "risk_score" in df:
                    df = df.sort_values("risk_score", ascending=False)
                st.dataframe(df[display_cols], use_container_width=True, hide_index=True)
                high = sum(str(x).upper() == "HIGH" for x in df.get("risk_level", []))
                moderate = sum(str(x).upper() == "MODERATE" for x in df.get("risk_level", []))
                low = sum(str(x).upper() == "LOW" for x in df.get("risk_level", []))
                a, b, c = st.columns(3)
                a.metric("High risk", high)
                b.metric("Moderate risk", moderate)
                c.metric("Low risk", low)
            else:
                st.info("No district analyses have been saved yet. Start an analysis from District Analysis.")
        except Exception as exc:
            st.error(f"Could not load statewide analyses: {exc}")
    with right:
        st.markdown("#### Recent alerts")
        try:
            alerts = api_request("GET", "/alerts", params={"limit": 12}).get("alerts", [])
            if alerts:
                for item in alerts:
                    sev = str(item.get("severity", "INFO")).upper()
                    st.markdown(
                        f"<div style='border-left:4px solid {risk_color(sev)};padding:9px 12px;margin:8px 0;background:#101e2d;border-radius:5px'>"
                        f"<b>{item.get('district','Unknown')} · {sev}</b><br>{item.get('message','No message')}<br>"
                        f"<span class='muted'>{fmt_date(item.get('created_at'))}</span></div>",
                        unsafe_allow_html=True,
                    )
            else:
                st.info("No alerts are currently stored.")
        except Exception as exc:
            st.warning(f"Alerts unavailable: {exc}")
    st.caption("Overview reflects analyses already stored by the backend; it does not imply that all 38 districts have been scanned recently.")

elif page == "District Analysis":
    st.subheader(f"District intelligence · {selected_district}")
    st.write("Run the existing backend pipeline for this district. The backend retrieves Sentinel-1 data, runs the supplied U-Net model, fuses river and historical context, and stores the result.")
    col1, col2 = st.columns([1, 3])
    with col1:
        run_clicked = st.button("Run satellite analysis", type="primary", use_container_width=True)
    if run_clicked:
        try:
            queued = api_request("POST", f"/analysis/{requests.utils.quote(selected_district, safe='')}", timeout=45)
            job = queued.get("job", queued)
            job_id = job.get("job_id")
            if not job_id:
                st.success("Analysis request accepted.")
            else:
                progress = st.progress(0)
                status_box = st.empty()
                for i in range(90):
                    state_data = api_request("GET", f"/jobs/{job_id}", timeout=15)
                    state = state_data.get("job", {})
                    status = str(state.get("status", "queued")).lower()
                    progress.progress(min((i + 1) / 90, 0.98))
                    status_box.info(f"Analysis status: {status} · {state.get('message', 'Processing satellite and geospatial data…')}")
                    if status == "complete":
                        progress.progress(1.0)
                        status_box.success("Analysis completed. Results are shown below.")
                        break
                    if status == "failed":
                        raise RuntimeError(state.get("error") or state.get("message") or "Analysis job failed")
                    time.sleep(2)
                else:
                    status_box.warning("Analysis is still running. Refresh the latest result in a moment.")
            st.cache_data.clear()
            st.rerun()
        except Exception as exc:
            st.error(f"Could not complete analysis: {exc}")

    try:
        latest = api_request("GET", f"/analysis/{requests.utils.quote(selected_district, safe='')}/latest").get("analysis")
        if latest:
            st.markdown("---")
            risk = str(latest.get("risk_level", "UNKNOWN")).upper()
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Risk level", risk)
            m2.metric("Risk score", f"{safe_float(latest.get('risk_score')):.1f} / 10")
            m3.metric("Flood extent", f"{safe_float(latest.get('flood_pct_current')):.2f}%")
            m4.metric("Affected area", f"{safe_float(latest.get('affected_area_km2')):,.2f} km²")
            st.caption(f"Last analysed: {fmt_date(latest.get('created_at'))} · Model: {latest.get('model_used','—')} · Confidence: {latest.get('confidence','—')}")
            if latest.get("flood_pct_baseline") is not None:
                chart_data = pd.DataFrame({"Period": ["Archived SAR reference", "Current observation"], "Flood extent (%)": [safe_float(latest.get("flood_pct_baseline")), safe_float(latest.get("flood_pct_current"))]})
            else:
                chart_data = pd.DataFrame({"Period": ["Current observation"], "Flood extent (%)": [safe_float(latest.get("flood_pct_current"))]})
                st.caption("Archived SAR reference unavailable for this analysis; only the current observation is charted.")
            st.bar_chart(chart_data.set_index("Period"))
            try:
                image_bytes = api_request("GET", f"/analysis/{requests.utils.quote(selected_district, safe='')}/image")
                st.image(image_bytes, caption=f"Flood extent overlay · {selected_district}", use_container_width=True)
            except Exception as image_exc:
                st.info(f"No flood overlay is available for this analysis: {image_exc}")
            with st.expander("Full analysis record"):
                st.json({k: v for k, v in latest.items() if k != "map_image_base64"})
            if st.button("Run four-agent disaster workflow", key="pipeline_btn"):
                with st.spinner("Running Data Fusion → Intelligence → Simulation → Response…"):
                    result = api_request("POST", f"/pipeline/{requests.utils.quote(selected_district, safe='')}", payload={})
                st.success("Disaster workflow completed.")
                st.json(result.get("pipeline", result))
        else:
            st.info("No saved analysis for this district yet.")
    except Exception as exc:
        if "ANALYSIS_NOT_FOUND" in str(exc) or "404" in str(exc):
            st.info("No saved analysis for this district yet. Select Run satellite analysis to create one.")
        else:
            st.warning(f"Latest analysis could not be loaded: {exc}")

elif page == "River Monitoring":
    st.subheader("Tamil Nadu river monitoring")
    refresh = st.button("Refresh river observations", type="primary")
    try:
        params = {"force_refresh": "true"} if refresh else {}
        data = api_request("GET", "/rivers", params=params)
        stations = data.get("stations", [])
        st.caption(f"Source: {data.get('source','unknown')} · Fetched: {fmt_date(data.get('fetched_at'))}")
        if stations:
            df = pd.DataFrame(stations)
            st.dataframe(df, use_container_width=True, hide_index=True)
            if "status" in df.columns:
                counts = df["status"].astype(str).str.upper().value_counts().rename_axis("Status").reset_index(name="Stations")
                st.bar_chart(counts.set_index("Status"))
        else:
            st.info("The API returned no river station observations.")
    except Exception as exc:
        st.warning(f"River data is not available: {exc}")
        st.info("Configure an authorised TN_RIVER_DATA_URL in the backend .env. A portal landing page is not a machine-readable feed.")

elif page == "Alerts":
    st.subheader("Flood alerts")
    f1, f2 = st.columns(2)
    with f1:
        district_filter = st.selectbox("District filter", ["All districts"] + districts)
    with f2:
        severity_filter = st.selectbox("Severity", ["All", "HIGH", "MODERATE", "LOW"])
    params: dict[str, Any] = {"limit": 200}
    if district_filter != "All districts":
        params["district"] = district_filter
    if severity_filter != "All":
        params["severity"] = severity_filter
    try:
        alerts = api_request("GET", "/alerts", params=params).get("alerts", [])
        if alerts:
            for alert in alerts:
                severity = str(alert.get("severity", "INFO")).upper()
                st.markdown(
                    f"<div style='border:1px solid #263b4d;border-left:5px solid {risk_color(severity)};padding:14px;margin:10px 0;border-radius:9px'>"
                    f"<b>{alert.get('district','Unknown')} · {severity}</b><br>{alert.get('message','')}<br>"
                    f"<span class='muted'>Source: {alert.get('source','—')} · {fmt_date(alert.get('created_at'))}</span></div>",
                    unsafe_allow_html=True,
                )
        else:
            st.info("No alerts match these filters.")
    except Exception as exc:
        st.error(f"Could not retrieve alerts: {exc}")

elif page == "AI Assistant":
    st.subheader("Flood knowledge assistant")
    st.caption("Answers are generated by the existing backend RAG service. Availability depends on its configured Tamil Nadu knowledge corpus and LLM provider.")
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("sources"):
                st.caption("Sources: " + ", ".join(message["sources"]))
    question = st.chat_input("Ask about flood preparedness, district risk, or response…")
    if question:
        st.session_state.chat_history.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            with st.spinner("Searching the configured knowledge base…"):
                try:
                    answer = api_request("POST", "/chat", payload={"question": question, "top_k": 5}, timeout=120)
                    text = answer.get("answer") or answer.get("response") or answer.get("message") or str(answer)
                    sources = answer.get("sources", [])
                    st.markdown(text)
                    if sources:
                        st.caption("Sources: " + ", ".join(map(str, sources)))
                    st.session_state.chat_history.append({"role": "assistant", "content": text, "sources": sources})
                except Exception as exc:
                    st.error(f"Assistant unavailable: {exc}")

st.markdown("---")
st.markdown(
    "<div class='muted'>FloodSense TN · Streamlit interface for the existing FastAPI services. "
    "Satellite results and risk scores are experimental until validated against Tamil Nadu reference data and ground observations.</div>",
    unsafe_allow_html=True,
)
