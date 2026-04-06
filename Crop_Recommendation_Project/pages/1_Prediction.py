"""
CropSense AI — Crop Prediction Page
"""

import streamlit as st
import numpy as np
import pickle
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))
from utils.crop_data import CROP_INFO, PARAMETER_INFO

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Crop Prediction | CropSense AI",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ──────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1B5E20 0%, #2E7D32 50%, #388E3C 100%);
    }
    [data-testid="stSidebar"] * { color: #E8F5E9 !important; }

    .page-header {
        background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 60%, #43A047 100%);
        padding: 2rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 20px rgba(27,94,32,0.3);
    }
    .page-header h1 { color: #FFFFFF; margin: 0; font-size: 2rem; }
    .page-header p  { color: #C8E6C9; margin: 0.5rem 0 0; font-size: 1rem; }

    .param-card {
        background: #FFFFFF;
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #43A047;
        margin-bottom: 0.75rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }
    .param-label { font-size: 0.8rem; color: #558B2F; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; }
    .param-hint  { font-size: 0.75rem; color: #9E9E9E; margin-top: 0.2rem; }

    .result-card {
        border-radius: 20px;
        padding: 2.5rem;
        text-align: center;
        box-shadow: 0 12px 40px rgba(0,0,0,0.15);
        margin: 1rem 0;
        animation: fadeInUp 0.5s ease;
    }
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(20px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    .result-emoji   { font-size: 5rem; }
    .result-name    { font-size: 2rem; font-weight: 700; margin: 0.5rem 0; text-transform: capitalize; }
    .result-sci     { font-size: 0.9rem; opacity: 0.8; font-style: italic; }
    .result-badge   {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin: 0.2rem;
        background: rgba(255,255,255,0.2);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255,255,255,0.3);
    }

    .info-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.75rem;
        margin-top: 1rem;
    }
    .info-item {
        background: rgba(255,255,255,0.15);
        border-radius: 10px;
        padding: 0.75rem;
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255,255,255,0.2);
    }
    .info-item-label { font-size: 0.7rem; opacity: 0.8; text-transform: uppercase; letter-spacing: 0.5px; }
    .info-item-value { font-size: 0.9rem; font-weight: 600; margin-top: 0.15rem; }

    .section-header {
        font-size: 1.2rem;
        font-weight: 600;
        color: #1B5E20;
        border-bottom: 2px solid #A5D6A7;
        padding-bottom: 0.4rem;
        margin: 1.25rem 0 1rem;
    }

    .tip-box {
        background: #E8F5E9;
        border: 1px solid #A5D6A7;
        border-radius: 10px;
        padding: 0.75rem 1rem;
        font-size: 0.85rem;
        color: #1B5E20;
        margin-top: 0.5rem;
    }

    #MainMenu { visibility: hidden; }
    footer     { visibility: hidden; }
    header     { visibility: hidden; }

    .stButton > button {
        background: linear-gradient(135deg, #2E7D32, #43A047) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        padding: 0.75rem 2rem !important;
        width: 100% !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #1B5E20, #2E7D32) !important;
        box-shadow: 0 6px 20px rgba(46,125,50,0.45) !important;
        transform: translateY(-2px) !important;
    }

    [data-testid="metric-container"] {
        background: #FFFFFF;
        border: 1px solid #C8E6C9;
        border-radius: 10px;
        padding: 0.75rem;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
        <div style='text-align:center; padding:1rem 0;'>
            <div style='font-size:2.5rem;'>🌾</div>
            <div style='font-size:1.2rem; font-weight:700;'>CropSense AI</div>
            <div style='font-size:0.8rem; color:#A5D6A7; margin-top:0.2rem;'>Prediction Engine</div>
        </div>
        <hr style='border-color:rgba(255,255,255,0.2);'>
        <div style='color:#C8E6C9; font-size:0.82rem; padding:0.5rem 0;'>
        <b>💡 Tips:</b><br><br>
        • Use a <b>soil test kit</b> for accurate N, P, K values<br><br>
        • Check your local weather station for temperature & humidity<br><br>
        • pH 6–7 is ideal for most crops<br><br>
        • Use 30-year rainfall averages for best results
        </div>
        <hr style='border-color:rgba(255,255,255,0.2);'>
        <div style='color:#A5D6A7; font-size:0.78rem; text-align:center; padding-top:0.5rem;'>
        Trained ML Model<br>22 Crop Categories
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── Page header ──────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="page-header">
        <h1>🌾 Crop Prediction</h1>
        <p>Enter your soil and climate parameters below to get an AI-powered crop recommendation</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Load model ───────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def load_model():
    model_path = BASE_DIR / "crop_prediction_model.pkl"
    with open(model_path, "rb") as f:
        return pickle.load(f)

try:
    model = load_model()
    model_ok = True
    model_name = type(model).__name__
except Exception as e:
    st.error(f"⚠️ Could not load model: {e}")
    model_ok = False
    model_name = "Unknown"

# ── Layout: inputs on left, result on right ──────────────────────────────────
input_col, result_col = st.columns([1, 1], gap="large")

with input_col:
    st.markdown('<div class="section-header">🧪 Soil Nutrient Parameters</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="param-label">🟢 Nitrogen (N) kg/ha</div>', unsafe_allow_html=True)
        N = st.slider("N", min_value=0, max_value=140, value=60, label_visibility="collapsed")
        st.markdown(f'<div class="param-hint">Current: <b>{N} kg/ha</b> · Essential for leaf growth</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="param-label">🟡 Phosphorus (P) kg/ha</div>', unsafe_allow_html=True)
        P = st.slider("P", min_value=5, max_value=145, value=50, label_visibility="collapsed")
        st.markdown(f'<div class="param-hint">Current: <b>{P} kg/ha</b> · Supports root & flower development</div>', unsafe_allow_html=True)

    st.markdown('<div style="margin-top:0.75rem"></div>', unsafe_allow_html=True)
    st.markdown('<div class="param-label">🔵 Potassium (K) kg/ha</div>', unsafe_allow_html=True)
    K = st.slider("K", min_value=5, max_value=205, value=48, label_visibility="collapsed")
    st.markdown(f'<div class="param-hint">Current: <b>{K} kg/ha</b> · Strengthens disease resistance & water regulation</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-header">🌡️ Climate Parameters</div>', unsafe_allow_html=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="param-label">🌡️ Temperature (°C)</div>', unsafe_allow_html=True)
        temperature = st.slider("Temp", min_value=8.0, max_value=44.0, value=25.0, step=0.5, label_visibility="collapsed")
        st.markdown(f'<div class="param-hint">Current: <b>{temperature}°C</b></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="param-label">💧 Humidity (%)</div>', unsafe_allow_html=True)
        humidity = st.slider("Humidity", min_value=14.0, max_value=100.0, value=71.0, step=0.5, label_visibility="collapsed")
        st.markdown(f'<div class="param-hint">Current: <b>{humidity}%</b></div>', unsafe_allow_html=True)

    st.markdown('<div style="margin-top:0.75rem"></div>', unsafe_allow_html=True)
    c5, c6 = st.columns(2)
    with c5:
        st.markdown('<div class="param-label">⚗️ Soil pH</div>', unsafe_allow_html=True)
        ph = st.slider("pH", min_value=3.5, max_value=10.0, value=6.5, step=0.1, label_visibility="collapsed")
        ph_desc = "Acidic" if ph < 6.0 else ("Neutral" if ph <= 7.5 else "Alkaline")
        st.markdown(f'<div class="param-hint">Current: <b>{ph}</b> ({ph_desc})</div>', unsafe_allow_html=True)
    with c6:
        st.markdown('<div class="param-label">🌧️ Rainfall (mm)</div>', unsafe_allow_html=True)
        rainfall = st.slider("Rainfall", min_value=20.0, max_value=300.0, value=103.0, step=1.0, label_visibility="collapsed")
        st.markdown(f'<div class="param-hint">Current: <b>{rainfall} mm</b>/year</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🔍 Analyze & Recommend Crop", use_container_width=True):
        st.session_state["predict"] = True
        st.session_state["inputs"] = [N, P, K, temperature, humidity, ph, rainfall]

# ── Result column ─────────────────────────────────────────────────────────────
with result_col:

    if st.session_state.get("predict") and model_ok:
        inputs = st.session_state["inputs"]
        input_array = np.array([inputs])
        prediction = model.predict(input_array)[0]
        crop = prediction.lower().strip()

        crop_data = CROP_INFO.get(crop, {
            "emoji": "🌿",
            "scientific_name": "N/A",
            "season": "N/A",
            "water_requirement": "N/A",
            "temperature_range": "N/A",
            "soil_type": "N/A",
            "ph_range": "N/A",
            "description": f"{crop.capitalize()} is recommended for your soil and climate conditions.",
            "uses": "N/A",
            "color_start": "#43A047",
            "color_end": "#1B5E20",
            "text_color": "#FFFFFF",
        })

        # ── Result card ───────────────────────────────────────────────────────
        st.markdown(
            f"""
            <div class="result-card" style="
                background: linear-gradient(135deg, {crop_data['color_start']}, {crop_data['color_end']});
                color: {crop_data['text_color']};
            ">
                <div class="result-emoji">{crop_data['emoji']}</div>
                <div class="result-name">{crop.capitalize()}</div>
                <div class="result-sci">{crop_data.get('scientific_name','')}</div>
                <div style="margin-top:0.75rem;">
                    <span class="result-badge">🌱 Recommended Crop</span>
                    <span class="result-badge">✅ Best Match</span>
                </div>
                <div class="info-grid">
                    <div class="info-item">
                        <div class="info-item-label">📅 Season</div>
                        <div class="info-item-value">{crop_data.get('season','N/A')}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-item-label">💧 Water Need</div>
                        <div class="info-item-value">{crop_data.get('water_requirement','N/A')}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-item-label">🌡️ Temp Range</div>
                        <div class="info-item-value">{crop_data.get('temperature_range','N/A')}</div>
                    </div>
                    <div class="info-item">
                        <div class="info-item-label">⚗️ pH Range</div>
                        <div class="info-item-value">{crop_data.get('ph_range','N/A')}</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # ── Description ───────────────────────────────────────────────────────
        with st.expander("📖 About this crop", expanded=True):
            st.write(crop_data.get("description", ""))
            uses = crop_data.get("uses", "")
            if uses and uses != "N/A":
                st.markdown(f"**Common Uses:** {uses}")
            soil_type = crop_data.get("soil_type", "")
            if soil_type and soil_type != "N/A":
                st.markdown(f"**Preferred Soil:** {soil_type}")

        # ── Radar chart of input parameters ──────────────────────────────────
        st.markdown('<div class="section-header">📡 Soil Parameter Profile</div>', unsafe_allow_html=True)

        # Normalize inputs to 0-1 for radar
        param_labels = ["Nitrogen", "Phosphorus", "Potassium", "Temperature", "Humidity", "pH", "Rainfall"]
        param_maxes  = [140, 145, 205, 44, 100, 10, 300]
        param_values = [N, P, K, temperature, humidity, ph, rainfall]
        normalized   = [v / m for v, m in zip(param_values, param_maxes)]

        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=normalized + [normalized[0]],
            theta=param_labels + [param_labels[0]],
            fill="toself",
            fillcolor="rgba(76,175,80,0.25)",
            line=dict(color="#2E7D32", width=2),
            name="Your Parameters",
        ))
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 1], tickformat=".0%", gridcolor="#E8F5E9"),
                angularaxis=dict(gridcolor="#E8F5E9"),
                bgcolor="#FAFAFA",
            ),
            showlegend=False,
            height=280,
            margin=dict(l=30, r=30, t=20, b=20),
            paper_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig_radar, use_container_width=True)

        # ── Input summary metrics ─────────────────────────────────────────────
        st.markdown('<div class="section-header">📋 Input Summary</div>', unsafe_allow_html=True)
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("N (kg/ha)", N)
        m2.metric("P (kg/ha)", P)
        m3.metric("K (kg/ha)", K)
        m4.metric("Temperature", f"{temperature}°C")
        m5, m6, m7 = st.columns(3)
        m5.metric("Humidity", f"{humidity}%")
        m6.metric("Soil pH", ph)
        m7.metric("Rainfall", f"{rainfall} mm")

    elif not st.session_state.get("predict"):
        # Placeholder before prediction
        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #E8F5E9, #F1F8E9);
                border: 2px dashed #A5D6A7;
                border-radius: 16px;
                padding: 3rem 2rem;
                text-align: center;
                margin-top: 2rem;
            ">
                <div style="font-size:4rem;">🌾</div>
                <div style="font-size:1.3rem; font-weight:600; color:#1B5E20; margin:0.75rem 0;">
                    Your Recommendation Will Appear Here
                </div>
                <div style="font-size:0.9rem; color:#558B2F;">
                    Adjust the parameters on the left and click<br>
                    <b>"Analyze & Recommend Crop"</b> to get started.
                </div>
                <div style="margin-top:1.5rem; display:flex; justify-content:center; gap:1rem; flex-wrap:wrap;">
                    <span style="background:#C8E6C9; padding:0.3rem 0.75rem; border-radius:20px; font-size:0.8rem; color:#1B5E20;">🌽 Maize</span>
                    <span style="background:#C8E6C9; padding:0.3rem 0.75rem; border-radius:20px; font-size:0.8rem; color:#1B5E20;">🍌 Banana</span>
                    <span style="background:#C8E6C9; padding:0.3rem 0.75rem; border-radius:20px; font-size:0.8rem; color:#1B5E20;">🌾 Rice</span>
                    <span style="background:#C8E6C9; padding:0.3rem 0.75rem; border-radius:20px; font-size:0.8rem; color:#1B5E20;">☕ Coffee</span>
                    <span style="background:#C8E6C9; padding:0.3rem 0.75rem; border-radius:20px; font-size:0.8rem; color:#1B5E20;">🥭 Mango</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Reference table: ideal ranges ─────────────────────────────────────────────
with st.expander("📊 Ideal Parameter Ranges by Crop Category", expanded=False):
    ref_data = {
        "Crop": ["Rice", "Maize", "Legumes (avg)", "Fruits (avg)", "Cotton", "Jute", "Coffee"],
        "N (kg/ha)": ["80–120", "120–180", "15–40", "50–200", "80–120", "60–80", "60–100"],
        "P (kg/ha)": ["40–60", "60–80", "20–60", "30–100", "40–60", "20–40", "30–60"],
        "K (kg/ha)": ["40–60", "40–60", "15–60", "60–400", "40–80", "20–40", "60–120"],
        "Temp (°C)": ["20–35", "18–32", "10–35", "15–38", "21–30", "24–38", "15–28"],
        "Humidity (%)": ["70–90", "60–80", "40–70", "50–90", "50–70", "70–90", "60–80"],
        "pH": ["5.5–7.0", "5.8–7.0", "5.5–8.0", "5.5–7.5", "5.5–8.0", "6.0–7.5", "5.5–6.5"],
    }
    st.dataframe(pd.DataFrame(ref_data), hide_index=True, use_container_width=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div style="background:linear-gradient(135deg,#1B5E20,#2E7D32); color:#C8E6C9;
                text-align:center; padding:1rem; border-radius:10px; margin-top:1.5rem;
                font-size:0.8rem;">
    🌾 CropSense AI · Random Forest Classifier · 98.86% Accuracy · 2,200+ Training Records
    </div>
    """,
    unsafe_allow_html=True,
)
