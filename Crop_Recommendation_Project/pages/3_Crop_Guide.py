"""
CropSense AI — Crop Knowledge Base / Guide Page
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))
from utils.crop_data import CROP_INFO, CROP_SEASON_MAP

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Crop Guide | CropSense AI",
    page_icon="🌱",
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

    .crop-card {
        border-radius: 14px;
        padding: 1.2rem;
        text-align: center;
        cursor: pointer;
        transition: transform 0.2s, box-shadow 0.2s;
        box-shadow: 0 4px 14px rgba(0,0,0,0.1);
        margin-bottom: 0.5rem;
        height: 140px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    .crop-card:hover { transform: translateY(-4px); box-shadow: 0 10px 28px rgba(0,0,0,0.18); }
    .crop-emoji      { font-size: 2.5rem; line-height: 1; }
    .crop-name       { font-size: 0.75rem; font-weight: 700; margin-top: 0.4rem; text-transform: capitalize; }
    .crop-sci        { font-size: 0.6rem; opacity: 0.75; font-style: italic; margin-top: 0.1rem; }

    .detail-card {
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.12);
        margin-bottom: 1.5rem;
    }

    .detail-badge {
        display: inline-block;
        padding: 0.3rem 0.75rem;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
        margin: 0.2rem;
        background: rgba(255,255,255,0.2);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255,255,255,0.3);
    }

    .info-row {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 0.75rem;
        margin-top: 1rem;
    }
    .info-box {
        background: rgba(255,255,255,0.15);
        border-radius: 10px;
        padding: 0.75rem;
        border: 1px solid rgba(255,255,255,0.25);
        backdrop-filter: blur(4px);
    }
    .info-box-label { font-size: 0.65rem; text-transform: uppercase; letter-spacing: 0.5px; opacity: 0.8; }
    .info-box-value { font-size: 0.85rem; font-weight: 600; margin-top: 0.2rem; }

    .season-badge {
        padding: 0.3rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
        margin: 0.2rem;
    }

    .section-header {
        font-size: 1.2rem;
        font-weight: 600;
        color: #1B5E20;
        border-bottom: 2px solid #A5D6A7;
        padding-bottom: 0.4rem;
        margin: 1.5rem 0 1rem;
    }

    #MainMenu { visibility: hidden; }
    footer     { visibility: hidden; }
    header     { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
        <div style='text-align:center; padding:1rem 0;'>
            <div style='font-size:2.5rem;'>🌱</div>
            <div style='font-size:1.2rem; font-weight:700;'>Crop Guide</div>
            <div style='font-size:0.8rem; color:#A5D6A7; margin-top:0.2rem;'>22 Crop Knowledge Base</div>
        </div>
        <hr style='border-color:rgba(255,255,255,0.2);'>
        """,
        unsafe_allow_html=True,
    )
    # Search
    search = st.text_input("🔍 Search crops...", placeholder="e.g. rice, mango...", label_visibility="collapsed")

    st.markdown(
        """
        <hr style='border-color:rgba(255,255,255,0.2);'>
        <div style='color:#C8E6C9; font-size:0.82rem; padding:0.5rem 0;'>
        <b>📌 Filter by season:</b>
        </div>
        """,
        unsafe_allow_html=True,
    )
    season_filter = st.selectbox(
        "Season",
        options=["All Seasons"] + list(CROP_SEASON_MAP.keys()),
        label_visibility="collapsed",
    )

# ── Page header ──────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="page-header">
        <h1>🌱 Crop Knowledge Base</h1>
        <p>Detailed information about all 22 crops — growing conditions, seasons, nutrient needs & more</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Filter crops ──────────────────────────────────────────────────────────────
filtered_crops = list(CROP_INFO.keys())

if search:
    filtered_crops = [c for c in filtered_crops if search.lower() in c.lower()]

if season_filter != "All Seasons":
    season_crops = CROP_SEASON_MAP.get(season_filter, [])
    filtered_crops = [c for c in filtered_crops if c in season_crops]

if not filtered_crops:
    st.warning("No crops found matching your search. Try a different keyword.")
    st.stop()

# ── Crop grid (cards) ─────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🌿 Click a Crop to See Full Details</div>', unsafe_allow_html=True)

GRID_COLS = 7
rows = [filtered_crops[i : i + GRID_COLS] for i in range(0, len(filtered_crops), GRID_COLS)]

for row in rows:
    cols = st.columns(GRID_COLS)
    for idx, crop in enumerate(row):
        info = CROP_INFO[crop]
        with cols[idx]:
            if st.button(
                f"{info['emoji']}\n{crop.capitalize()}",
                key=f"card_{crop}",
                use_container_width=True,
            ):
                st.session_state["selected_crop"] = crop

# ── Crop detail panel ─────────────────────────────────────────────────────────
selected = st.session_state.get("selected_crop", filtered_crops[0])
if selected not in CROP_INFO:
    selected = filtered_crops[0]

info = CROP_INFO[selected]

st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f'<div class="section-header">📖 {info["emoji"]} {selected.capitalize()} — Full Profile</div>', unsafe_allow_html=True)

detail_left, detail_right = st.columns([1.1, 1], gap="large")

with detail_left:
    # Main detail card
    st.markdown(
        f"""
        <div class="detail-card" style="
            background: linear-gradient(135deg, {info['color_start']}, {info['color_end']});
            color: {info['text_color']};
        ">
            <div style="font-size:4rem; text-align:center;">{info['emoji']}</div>
            <div style="font-size:1.8rem; font-weight:700; text-align:center; margin:0.3rem 0; text-transform:capitalize;">
                {selected}
            </div>
            <div style="text-align:center; font-style:italic; font-size:0.9rem; opacity:0.85;">
                {info['scientific_name']}
            </div>
            <div style="text-align:center; margin-top:0.5rem;">
                <span class="detail-badge">{info['family']}</span>
                <span class="detail-badge">{info['season']}</span>
            </div>

            <div style="margin-top:1rem; font-size:0.9rem; line-height:1.6; opacity:0.95;">
                {info['description']}
            </div>

            <div class="info-row">
                <div class="info-box">
                    <div class="info-box-label">💧 Water Need</div>
                    <div class="info-box-value">{info['water_requirement']}</div>
                </div>
                <div class="info-box">
                    <div class="info-box-label">🌡️ Temperature</div>
                    <div class="info-box-value">{info['temperature_range']}</div>
                </div>
                <div class="info-box">
                    <div class="info-box-label">⚗️ Soil pH</div>
                    <div class="info-box-value">{info['ph_range']}</div>
                </div>
                <div class="info-box">
                    <div class="info-box-label">🌱 Soil Type</div>
                    <div class="info-box-value">{info['soil_type']}</div>
                </div>
                <div class="info-box">
                    <div class="info-box-label">🟢 N (kg/ha)</div>
                    <div class="info-box-value">{info['nitrogen']}</div>
                </div>
                <div class="info-box">
                    <div class="info-box-label">🟡 P (kg/ha)</div>
                    <div class="info-box-value">{info['phosphorus']}</div>
                </div>
            </div>

            <div style="margin-top:1rem; font-size:0.85rem;">
                <b>🔧 Common Uses:</b> {info['uses']}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with detail_right:
    # Nutrient requirements bar chart
    st.markdown("**🧪 Nutrient Requirements**")

    n_range  = [int(x) for x in info["nitrogen"].replace(" kg/ha", "").split("–")]
    p_range  = [int(x) for x in info["phosphorus"].replace(" kg/ha", "").split("–")]
    k_range  = [int(x) for x in info["potassium"].replace(" kg/ha", "").split("–")]
    n_mid    = sum(n_range) / 2
    p_mid    = sum(p_range) / 2
    k_mid    = sum(k_range) / 2

    fig_nutr = go.Figure()
    fig_nutr.add_trace(go.Bar(
        x=["Nitrogen (N)", "Phosphorus (P)", "Potassium (K)"],
        y=[n_mid, p_mid, k_mid],
        error_y=dict(
            type="data",
            symmetric=False,
            array=[n_range[1] - n_mid, p_range[1] - p_mid, k_range[1] - k_mid],
            arrayminus=[n_mid - n_range[0], p_mid - p_range[0], k_mid - k_range[0]],
            color="#1B5E20",
        ),
        marker_color=[info["color_start"], info["color_start"], info["color_start"]],
        marker_line_color=info["color_end"],
        marker_line_width=2,
        text=[f"{n_mid:.0f}", f"{p_mid:.0f}", f"{k_mid:.0f}"],
        textposition="outside",
    ))
    fig_nutr.update_layout(
        height=250,
        margin=dict(l=0, r=0, t=10, b=0),
        yaxis=dict(title="kg/ha", gridcolor="#E8F5E9"),
        plot_bgcolor="#FAFAFA",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter"),
        showlegend=False,
    )
    st.plotly_chart(fig_nutr, use_container_width=True)

    # Growing condition gauge — temperature
    st.markdown("**🌡️ Ideal Temperature Range**")
    temp_parts = info["temperature_range"].replace("°C", "").split("–")
    t_min, t_max = float(temp_parts[0]), float(temp_parts[1])
    t_mid = (t_min + t_max) / 2

    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=t_mid,
        title={"text": "Optimal Temp (°C)", "font": {"size": 13}},
        gauge={
            "axis": {"range": [0, 50], "tickwidth": 1},
            "bar": {"color": info["color_end"]},
            "bgcolor": "#E8F5E9",
            "borderwidth": 2,
            "bordercolor": info["color_start"],
            "steps": [
                {"range": [0, t_min], "color": "#ECEFF1"},
                {"range": [t_min, t_max], "color": info["color_start"] + "55"},
                {"range": [t_max, 50], "color": "#FFCCBC"},
            ],
            "threshold": {
                "line": {"color": "#B71C1C", "width": 3},
                "thickness": 0.8,
                "value": t_max,
            },
        },
        number={"suffix": "°C", "font": {"size": 28}},
    ))
    fig_gauge.update_layout(
        height=230,
        margin=dict(l=20, r=20, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter"),
    )
    st.plotly_chart(fig_gauge, use_container_width=True)

    # pH visual bar
    st.markdown("**⚗️ Soil pH Requirement**")
    ph_parts = info["ph_range"].split("–")
    ph_min, ph_max = float(ph_parts[0]), float(ph_parts[1])
    ph_mid = (ph_min + ph_max) / 2

    ph_categories = ["Very Acidic\n<4.5", "Acidic\n4.5–6", "Neutral\n6–7", "Alkaline\n7–8", "Very Alkaline\n>8"]
    ph_cat_midpoints = [3.5, 5.25, 6.5, 7.5, 8.5]
    ph_colors = ["#EF5350", "#FFA726", "#66BB6A", "#29B6F6", "#7E57C2"]

    fig_ph = go.Figure()
    for i, (cat, mid, color) in enumerate(zip(ph_categories, ph_cat_midpoints, ph_colors)):
        opacity = 0.9 if ph_min <= mid <= ph_max else 0.2
        fig_ph.add_trace(go.Bar(
            x=[cat],
            y=[1],
            marker_color=color,
            opacity=opacity,
            showlegend=False,
            hovertemplate=f"{cat}<extra></extra>",
        ))
    fig_ph.add_vline(x=ph_mid - 3.2, line_color=info["color_end"], line_width=3, annotation_text=f"Ideal: {ph_mid:.1f}")
    fig_ph.update_layout(
        height=130,
        margin=dict(l=0, r=0, t=20, b=0),
        yaxis=dict(visible=False),
        xaxis=dict(title=""),
        plot_bgcolor="#FAFAFA",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", size=10),
        bargap=0.05,
    )
    st.plotly_chart(fig_ph, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Seasonal calendar ─────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📅 Crop Seasonal Calendar</div>', unsafe_allow_html=True)
season_colors = {
    "Kharif": "#43A047",
    "Rabi": "#1976D2",
    "Summer/Zaid": "#FFA000",
    "Year-round": "#7B1FA2",
    "Autumn": "#E64A19",
}

sc_cols = st.columns(len(CROP_SEASON_MAP))
for col, (season, crops) in zip(sc_cols, CROP_SEASON_MAP.items()):
    with col:
        color = season_colors.get(season, "#43A047")
        crop_badges = "".join([
            f'<span style="background:{color}22; color:{color}; padding:0.15rem 0.4rem; border-radius:10px; font-size:0.72rem; font-weight:600; display:inline-block; margin:0.15rem; border:1px solid {color}44;">'
            f'{CROP_INFO.get(c, {}).get("emoji", "🌿")} {c.capitalize()}</span>'
            for c in crops
        ])
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, {color}15, {color}08);
                border: 1px solid {color}44;
                border-radius: 12px;
                padding: 1rem;
                border-top: 3px solid {color};
            ">
                <div style="font-size:0.9rem; font-weight:700; color:{color}; margin-bottom:0.5rem;">
                    {season}
                </div>
                {crop_badges}
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Comparison table ──────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📊 Quick Comparison — All Crops</div>', unsafe_allow_html=True)

table_data = []
for crop, info in CROP_INFO.items():
    table_data.append({
        "Crop": f"{info['emoji']} {crop.capitalize()}",
        "Scientific Name": info["scientific_name"],
        "Season": info["season"],
        "Water Need": info["water_requirement"],
        "Temperature (°C)": info["temperature_range"],
        "Soil pH": info["ph_range"],
        "N (kg/ha)": info["nitrogen"],
        "P (kg/ha)": info["phosphorus"],
        "K (kg/ha)": info["potassium"],
    })

df_table = pd.DataFrame(table_data)
st.dataframe(
    df_table,
    hide_index=True,
    use_container_width=True,
    column_config={
        "Crop": st.column_config.TextColumn("Crop", width="medium"),
        "Scientific Name": st.column_config.TextColumn("Scientific Name", width="medium"),
        "Water Need": st.column_config.TextColumn("Water Need", width="medium"),
    },
)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div style="background:linear-gradient(135deg,#1B5E20,#2E7D32); color:#C8E6C9;
                text-align:center; padding:1rem; border-radius:10px; margin-top:1.5rem;
                font-size:0.8rem;">
    🌱 CropSense AI · Crop Knowledge Base · 22 Crops Covered · Agronomic Data
    </div>
    """,
    unsafe_allow_html=True,
)
