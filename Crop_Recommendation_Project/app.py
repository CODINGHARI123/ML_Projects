"""
CropSense AI - Professional Crop Recommendation System
Main Home Page
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys
import os

# ── Page configuration ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="CropSense AI | Smart Crop Recommendation",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Add utils to path ────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).parent
sys.path.insert(0, str(BASE_DIR))
from utils.crop_data import CROP_INFO, MODEL_PERFORMANCE

# ── Global CSS ───────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    /* ─── Font & base ─── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    /* ─── Sidebar ─── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1B5E20 0%, #2E7D32 50%, #388E3C 100%);
    }
    [data-testid="stSidebar"] * { color: #E8F5E9 !important; }
    [data-testid="stSidebar"] .stSelectbox label { color: #A5D6A7 !important; }

    /* ─── Hero banner ─── */
    .hero-banner {
        background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 40%, #388E3C 70%, #43A047 100%);
        padding: 3rem 2rem;
        border-radius: 16px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(27,94,32,0.35);
    }
    .hero-title {
        font-size: 3rem;
        font-weight: 700;
        color: #FFFFFF;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .hero-subtitle {
        font-size: 1.2rem;
        color: #C8E6C9;
        margin-top: 0.5rem;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255,255,255,0.15);
        color: #FFFFFF;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        margin: 0.25rem;
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255,255,255,0.2);
    }

    /* ─── Feature cards ─── */
    .feature-card {
        background: #FFFFFF;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 2px 12px rgba(0,0,0,0.08);
        border-top: 4px solid #43A047;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        height: 100%;
    }
    .feature-card:hover { transform: translateY(-4px); box-shadow: 0 8px 24px rgba(0,0,0,0.12); }
    .feature-icon { font-size: 2.5rem; margin-bottom: 0.75rem; }
    .feature-title { font-size: 1.1rem; font-weight: 600; color: #1B5E20; margin-bottom: 0.5rem; }
    .feature-desc { font-size: 0.9rem; color: #616161; line-height: 1.5; }

    /* ─── Stat cards ─── */
    .stat-card {
        background: linear-gradient(135deg, #E8F5E9, #F1F8E9);
        border-radius: 12px;
        padding: 1.25rem;
        text-align: center;
        border: 1px solid #C8E6C9;
    }
    .stat-number { font-size: 2rem; font-weight: 700; color: #2E7D32; }
    .stat-label  { font-size: 0.85rem; color: #558B2F; font-weight: 500; margin-top: 0.25rem; }

    /* ─── Step cards ─── */
    .step-card {
        background: #FFFFFF;
        border-radius: 10px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 0.75rem;
        display: flex;
        align-items: flex-start;
        gap: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }
    .step-number {
        background: #2E7D32;
        color: white;
        width: 32px;
        height: 32px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 0.9rem;
        flex-shrink: 0;
    }
    .step-content h4 { margin: 0; color: #1B5E20; font-size: 1rem; }
    .step-content p  { margin: 0.25rem 0 0; color: #616161; font-size: 0.875rem; }

    /* ─── Section header ─── */
    .section-header {
        font-size: 1.4rem;
        font-weight: 600;
        color: #1B5E20;
        border-bottom: 2px solid #A5D6A7;
        padding-bottom: 0.5rem;
        margin-bottom: 1.25rem;
    }

    /* ─── Footer ─── */
    .footer {
        background: linear-gradient(135deg, #1B5E20, #2E7D32);
        color: #C8E6C9;
        text-align: center;
        padding: 1.5rem;
        border-radius: 12px;
        margin-top: 2rem;
        font-size: 0.875rem;
    }

    /* ─── Hide default streamlit branding ─── */
    #MainMenu { visibility: hidden; }
    footer     { visibility: hidden; }
    header     { visibility: hidden; }

    /* ─── Streamlit buttons ─── */
    .stButton > button {
        background: linear-gradient(135deg, #2E7D32, #43A047) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 0.5rem 1.5rem !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #1B5E20, #2E7D32) !important;
        box-shadow: 0 4px 12px rgba(46,125,50,0.4) !important;
        transform: translateY(-1px) !important;
    }

    /* ─── Metric cards ─── */
    [data-testid="metric-container"] {
        background: #FFFFFF;
        border: 1px solid #C8E6C9;
        border-radius: 10px;
        padding: 0.75rem 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
        <div style='text-align:center; padding: 1rem 0;'>
            <div style='font-size:3rem;'>🌾</div>
            <div style='font-size:1.3rem; font-weight:700; color:#FFFFFF;'>CropSense AI</div>
            <div style='font-size:0.8rem; color:#A5D6A7; margin-top:0.25rem;'>Smart Farming Assistant</div>
        </div>
        <hr style='border-color: rgba(255,255,255,0.2); margin: 0.5rem 0;'>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div style='padding: 0.5rem 0; color:#C8E6C9; font-size:0.85rem;'>
        <b>📌 Navigation</b><br><br>
        Use the <b>pages</b> in the sidebar to explore:<br><br>
        🌾 <b>Prediction</b> — Get crop recommendations<br><br>
        📊 <b>Analytics</b> — Explore dataset insights<br><br>
        🌱 <b>Crop Guide</b> — Learn about 22 crops<br>
        </div>
        <hr style='border-color: rgba(255,255,255,0.2);'>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div style='color:#A5D6A7; font-size:0.8rem; text-align:center; padding-top:0.5rem;'>
        Built with ❤️ using<br>Streamlit + Scikit-learn
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── Hero Section ─────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero-banner">
        <div class="hero-title">🌾 CropSense AI</div>
        <div class="hero-subtitle">AI-Powered Smart Crop Recommendation System</div>
        <div style="margin-top: 1rem;">
            <span class="hero-badge">🤖 Machine Learning</span>
            <span class="hero-badge">📊 Data Analytics</span>
            <span class="hero-badge">🌱 22 Crop Types</span>
            <span class="hero-badge">🎯 98.9% Accuracy</span>
            <span class="hero-badge">⚡ Real-time Prediction</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Feature Cards ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">✨ What CropSense AI Can Do For You</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
features = [
    {
        "icon": "🎯",
        "title": "Smart Prediction",
        "desc": "Input your soil parameters and climate data to get instant AI-powered crop recommendations tailored to your farm.",
    },
    {
        "icon": "📊",
        "title": "Data Analytics",
        "desc": "Explore interactive visualizations of crop patterns, soil correlations, and model performance metrics.",
    },
    {
        "icon": "🌱",
        "title": "Crop Knowledge Base",
        "desc": "Access a comprehensive guide for all 22 crops with growing conditions, water needs, and usage information.",
    },
    {
        "icon": "🤖",
        "title": "ML Powered",
        "desc": "Trained on 2,200+ records with Random Forest achieving 98.86% accuracy across all 22 crop categories.",
    },
]
for col, feat in zip([col1, col2, col3, col4], features):
    with col:
        st.markdown(
            f"""
            <div class="feature-card">
                <div class="feature-icon">{feat['icon']}</div>
                <div class="feature-title">{feat['title']}</div>
                <div class="feature-desc">{feat['desc']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Key Statistics ─────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📈 Key Statistics</div>', unsafe_allow_html=True)

sc1, sc2, sc3, sc4, sc5 = st.columns(5)
stats = [
    ("2,200+", "Training Records"),
    ("7", "Input Parameters"),
    ("22", "Crop Categories"),
    ("98.86%", "Model Accuracy"),
    ("6", "ML Models Tested"),
]
for col, (number, label) in zip([sc1, sc2, sc3, sc4, sc5], stats):
    with col:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-number">{number}</div>
                <div class="stat-label">{label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Two-column layout: How It Works + Model Accuracy ────────────────────────
left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown('<div class="section-header">🚀 How It Works</div>', unsafe_allow_html=True)
    steps = [
        ("1", "Enter Soil Parameters", "Provide N, P, K values from your soil test report along with pH level."),
        ("2", "Set Climate Conditions", "Input local temperature, humidity, and average annual rainfall."),
        ("3", "AI Analysis", "Our Random Forest model processes all 7 parameters simultaneously."),
        ("4", "Get Recommendation", "Receive the best crop for your conditions with detailed growing info."),
    ]
    for num, title, desc in steps:
        st.markdown(
            f"""
            <div class="step-card">
                <div class="step-number">{num}</div>
                <div class="step-content">
                    <h4>{title}</h4>
                    <p>{desc}</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

with right:
    st.markdown('<div class="section-header">🏆 Model Performance Comparison</div>', unsafe_allow_html=True)
    df_model = pd.DataFrame(MODEL_PERFORMANCE)
    fig = go.Figure()
    colors = ["#81C784", "#4CAF50", "#388E3C", "#2E7D32", "#1B5E20", "#A5D6A7"]
    for i, model in enumerate(df_model["Model"]):
        row = df_model[df_model["Model"] == model].iloc[0]
        fig.add_trace(
            go.Bar(
                name=model,
                x=["Accuracy", "Precision", "Recall", "F1 Score"],
                y=[row["Accuracy"], row["Precision"], row["Recall"], row["F1_Score"]],
                marker_color=colors[i],
                text=[f"{v:.1%}" for v in [row["Accuracy"], row["Precision"], row["Recall"], row["F1_Score"]]],
                textposition="outside",
                textfont=dict(size=9),
            )
        )
    fig.update_layout(
        barmode="group",
        height=340,
        margin=dict(l=0, r=0, t=10, b=0),
        legend=dict(orientation="h", yanchor="bottom", y=-0.35, xanchor="center", x=0.5, font=dict(size=10)),
        yaxis=dict(range=[0.90, 1.01], tickformat=".0%", gridcolor="#E8F5E9"),
        plot_bgcolor="#FAFAFA",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter"),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.caption("✅ Random Forest (dark green) achieves the best performance across all metrics.")

st.markdown("<br>", unsafe_allow_html=True)

# ── Crop Emoji Gallery ────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🌿 Supported Crops</div>', unsafe_allow_html=True)
st.caption("CropSense AI can recommend any of these 22 crop types based on your soil and climate conditions.")

crop_cols = st.columns(11)
for idx, (crop_name, info) in enumerate(CROP_INFO.items()):
    with crop_cols[idx % 11]:
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, {info['color_start']}, {info['color_end']});
                border-radius: 10px;
                padding: 0.6rem 0.3rem;
                text-align: center;
                margin-bottom: 0.5rem;
                box-shadow: 0 2px 6px rgba(0,0,0,0.1);
            ">
                <div style="font-size:1.6rem;">{info['emoji']}</div>
                <div style="
                    font-size:0.65rem;
                    font-weight:600;
                    color:{info['text_color']};
                    margin-top:0.2rem;
                    text-transform:capitalize;
                ">{crop_name}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Input Parameters Overview ─────────────────────────────────────────────────
st.markdown('<div class="section-header">🧪 Input Parameters Overview</div>', unsafe_allow_html=True)
param_data = {
    "Parameter": ["Nitrogen (N)", "Phosphorus (P)", "Potassium (K)", "Temperature", "Humidity", "pH", "Rainfall"],
    "Unit": ["kg/ha", "kg/ha", "kg/ha", "°C", "%", "scale", "mm"],
    "Min": [0, 5, 5, 8.0, 14.0, 3.5, 20.0],
    "Max": [140, 145, 205, 44.0, 100.0, 10.0, 300.0],
    "Importance": ["High", "High", "High", "Very High", "High", "Very High", "Very High"],
    "Role": [
        "Leaf & stem growth",
        "Root & flower development",
        "Disease resistance & water regulation",
        "Metabolic activity & growth rate",
        "Disease susceptibility & pollination",
        "Nutrient availability in soil",
        "Water availability & irrigation planning",
    ],
}
df_params = pd.DataFrame(param_data)
st.dataframe(
    df_params,
    hide_index=True,
    use_container_width=True,
    column_config={
        "Parameter": st.column_config.TextColumn("Parameter", width="medium"),
        "Importance": st.column_config.TextColumn("Importance"),
        "Role": st.column_config.TextColumn("Role", width="large"),
    },
)

# ── Call to Action ─────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
cta_col1, cta_col2, cta_col3 = st.columns([1, 2, 1])
with cta_col2:
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #E8F5E9, #F1F8E9);
            border: 2px solid #A5D6A7;
            border-radius: 16px;
            padding: 2rem;
            text-align: center;
        ">
            <div style="font-size:2.5rem;">🚀</div>
            <div style="font-size:1.2rem; font-weight:700; color:#1B5E20; margin:0.5rem 0;">
                Ready to find the perfect crop?
            </div>
            <div style="font-size:0.9rem; color:#558B2F; margin-bottom:1rem;">
                Navigate to <b>🌾 Prediction</b> in the sidebar to get started!
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── Footer ──────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="footer">
        <b>🌾 CropSense AI</b> — Smart Crop Recommendation System<br>
        Built with Streamlit · Scikit-learn · Plotly · Python<br>
        <span style="font-size:0.75rem; opacity:0.7;">
        Trained on 2,200+ agricultural records | Random Forest Classifier | 98.86% Accuracy
        </span>
    </div>
    """,
    unsafe_allow_html=True,
)
