"""
CropSense AI — Data Analytics & Visualization Page
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import plotly.figure_factory as ff
from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))
from utils.crop_data import CROP_INFO, MODEL_PERFORMANCE

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Analytics | CropSense AI",
    page_icon="📊",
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

    .stat-card {
        background: linear-gradient(135deg, #E8F5E9, #F1F8E9);
        border-radius: 12px;
        padding: 1.25rem;
        text-align: center;
        border: 1px solid #C8E6C9;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    .stat-number { font-size: 2rem; font-weight: 700; color: #2E7D32; }
    .stat-label  { font-size: 0.85rem; color: #558B2F; font-weight: 500; margin-top: 0.25rem; }

    .chart-card {
        background: #FFFFFF;
        border-radius: 12px;
        padding: 1.25rem;
        box-shadow: 0 2px 12px rgba(0,0,0,0.07);
        margin-bottom: 1rem;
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
            <div style='font-size:2.5rem;'>📊</div>
            <div style='font-size:1.2rem; font-weight:700;'>Analytics</div>
            <div style='font-size:0.8rem; color:#A5D6A7; margin-top:0.2rem;'>Data Insights</div>
        </div>
        <hr style='border-color:rgba(255,255,255,0.2);'>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div style='color:#C8E6C9; font-size:0.82rem; padding:0.5rem 0;'>
        <b>📌 Sections:</b><br><br>
        • Dataset Overview<br>
        • Crop Distribution<br>
        • Feature Analysis<br>
        • Correlation Heatmap<br>
        • Feature Boxplots<br>
        • Model Performance<br>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── Page header ──────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="page-header">
        <h1>📊 Data Analytics</h1>
        <p>Interactive visualizations and insights from the crop recommendation dataset</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Load data ─────────────────────────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def load_data():
    data_path = BASE_DIR / "Crop_dataset.csv"
    df = pd.read_csv(data_path)
    df.columns = df.columns.str.strip()
    # Standardize label column
    label_col = [c for c in df.columns if c.lower() == "label"][0]
    df = df.rename(columns={label_col: "label"})
    df["label"] = df["label"].str.lower().str.strip()
    return df

with st.spinner("Loading dataset..."):
    df = load_data()

feature_cols = [c for c in df.columns if c != "label"]

# ── Summary stats ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">📈 Dataset Overview</div>', unsafe_allow_html=True)
s1, s2, s3, s4, s5 = st.columns(5)
stats_items = [
    (f"{len(df):,}", "Total Records"),
    (str(len(feature_cols)), "Input Features"),
    (str(df["label"].nunique()), "Crop Types"),
    (f"{len(df) // df['label'].nunique()}", "Avg Records/Crop"),
    ("0", "Missing Values"),
]
for col, (num, lbl) in zip([s1, s2, s3, s4, s5], stats_items):
    with col:
        st.markdown(
            f'<div class="stat-card"><div class="stat-number">{num}</div><div class="stat-label">{lbl}</div></div>',
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)

# ── Descriptive statistics ────────────────────────────────────────────────────
with st.expander("📋 Descriptive Statistics", expanded=False):
    st.dataframe(df[feature_cols].describe().round(2), use_container_width=True)

# ── Row 1: Crop distribution + Pie chart ──────────────────────────────────────
st.markdown('<div class="section-header">🌿 Crop Distribution</div>', unsafe_allow_html=True)
dist_col1, dist_col2 = st.columns([3, 2], gap="large")

crop_counts = df["label"].value_counts().reset_index()
crop_counts.columns = ["Crop", "Count"]
crop_counts["Emoji"] = crop_counts["Crop"].map(lambda c: CROP_INFO.get(c, {}).get("emoji", "🌿"))
crop_counts["Display"] = crop_counts["Emoji"] + " " + crop_counts["Crop"].str.capitalize()

with dist_col1:
    color_seq = [CROP_INFO.get(c, {}).get("color_start", "#43A047") for c in crop_counts["Crop"]]
    fig_bar = px.bar(
        crop_counts,
        x="Display",
        y="Count",
        color="Count",
        color_continuous_scale=["#A5D6A7", "#2E7D32"],
        labels={"Display": "Crop", "Count": "Records"},
        title="Records per Crop Type",
    )
    fig_bar.update_layout(
        showlegend=False,
        coloraxis_showscale=False,
        xaxis_tickangle=-35,
        height=380,
        margin=dict(l=0, r=0, t=40, b=0),
        plot_bgcolor="#FAFAFA",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter"),
        title_font_color="#1B5E20",
    )
    fig_bar.update_traces(marker_line_width=0)
    st.plotly_chart(fig_bar, use_container_width=True)

with dist_col2:
    fig_pie = px.pie(
        crop_counts.head(10),
        names="Display",
        values="Count",
        title="Top 10 Crops by Records",
        color_discrete_sequence=px.colors.sequential.Greens_r,
        hole=0.4,
    )
    fig_pie.update_traces(textposition="outside", textinfo="label+percent")
    fig_pie.update_layout(
        height=380,
        margin=dict(l=0, r=0, t=40, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter"),
        showlegend=False,
        title_font_color="#1B5E20",
    )
    st.plotly_chart(fig_pie, use_container_width=True)

# ── Row 2: Feature distributions ─────────────────────────────────────────────
st.markdown('<div class="section-header">📉 Feature Distributions</div>', unsafe_allow_html=True)
sel_feat = st.selectbox(
    "Select feature to explore:",
    options=feature_cols,
    format_func=lambda f: {
        "N": "🟢 Nitrogen (N)",
        "P": "🟡 Phosphorus (P)",
        "K": "🔵 Potassium (K)",
        "temperature": "🌡️ Temperature",
        "humidity": "💧 Humidity",
        "ph": "⚗️ Soil pH",
        "rainfall": "🌧️ Rainfall",
    }.get(f, f),
)

fd1, fd2 = st.columns(2, gap="large")

with fd1:
    fig_hist = px.histogram(
        df,
        x=sel_feat,
        color="label",
        nbins=40,
        title=f"Distribution of {sel_feat.capitalize()} by Crop",
        opacity=0.7,
        color_discrete_sequence=px.colors.qualitative.Vivid,
    )
    fig_hist.update_layout(
        height=380,
        showlegend=False,
        margin=dict(l=0, r=0, t=40, b=0),
        plot_bgcolor="#FAFAFA",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter"),
        title_font_color="#1B5E20",
        bargap=0.05,
    )
    st.plotly_chart(fig_hist, use_container_width=True)

with fd2:
    fig_violin = px.violin(
        df,
        y=sel_feat,
        box=True,
        points=False,
        color_discrete_sequence=["#2E7D32"],
        title=f"Violin Plot — {sel_feat.capitalize()}",
    )
    fig_violin.update_layout(
        height=380,
        margin=dict(l=0, r=0, t=40, b=0),
        plot_bgcolor="#FAFAFA",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter"),
        title_font_color="#1B5E20",
    )
    st.plotly_chart(fig_violin, use_container_width=True)

# ── Row 3: Boxplots per crop for selected feature ──────────────────────────────
st.markdown('<div class="section-header">📦 Feature Boxplots by Crop</div>', unsafe_allow_html=True)
box_feat = st.selectbox(
    "Select feature for boxplot comparison:",
    options=feature_cols,
    index=0,
    key="box_feat",
    format_func=lambda f: {
        "N": "🟢 Nitrogen (N)",
        "P": "🟡 Phosphorus (P)",
        "K": "🔵 Potassium (K)",
        "temperature": "🌡️ Temperature",
        "humidity": "💧 Humidity",
        "ph": "⚗️ Soil pH",
        "rainfall": "🌧️ Rainfall",
    }.get(f, f),
)

# Sort crops by median for clean display
median_order = df.groupby("label")[box_feat].median().sort_values().index.tolist()
fig_box = px.box(
    df,
    x="label",
    y=box_feat,
    color="label",
    category_orders={"label": median_order},
    title=f"{box_feat.capitalize()} Distribution across All Crops",
    color_discrete_sequence=px.colors.qualitative.Vivid,
    points=False,
)
fig_box.update_xaxes(tickangle=-35)
fig_box.update_layout(
    showlegend=False,
    height=420,
    margin=dict(l=0, r=0, t=40, b=60),
    plot_bgcolor="#FAFAFA",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter"),
    title_font_color="#1B5E20",
)
st.plotly_chart(fig_box, use_container_width=True)

# ── Row 4: Correlation heatmap ────────────────────────────────────────────────
st.markdown('<div class="section-header">🔥 Feature Correlation Heatmap</div>', unsafe_allow_html=True)
corr = df[feature_cols].corr().round(3)
fig_heat = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale="RdYlGn",
    zmin=-1,
    zmax=1,
    title="Pearson Correlation Matrix — Soil & Climate Features",
    aspect="auto",
)
fig_heat.update_layout(
    height=480,
    margin=dict(l=0, r=0, t=40, b=0),
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", size=13),
    title_font_color="#1B5E20",
)
fig_heat.update_traces(textfont_size=13)
st.plotly_chart(fig_heat, use_container_width=True)

st.info(
    "**Interpretation:** Values close to +1 indicate strong positive correlation, "
    "close to -1 indicate strong negative correlation, and near 0 indicate no linear relationship."
)

# ── Row 5: Scatter matrix ─────────────────────────────────────────────────────
st.markdown('<div class="section-header">🔵 Feature Relationships (Scatter Plot)</div>', unsafe_allow_html=True)

sc1, sc2, sc3 = st.columns(3)
with sc1:
    x_feat = st.selectbox("X axis", feature_cols, index=0, key="sx")
with sc2:
    y_feat = st.selectbox("Y axis", feature_cols, index=3, key="sy")
with sc3:
    color_by = st.selectbox("Color by", ["label"] + feature_cols, index=0, key="sc")

fig_scatter = px.scatter(
    df,
    x=x_feat,
    y=y_feat,
    color=color_by,
    opacity=0.65,
    title=f"{x_feat.capitalize()} vs {y_feat.capitalize()} — colored by {color_by}",
    color_discrete_sequence=px.colors.qualitative.Vivid,
    hover_data=["label"],
)
fig_scatter.update_traces(marker=dict(size=5))
fig_scatter.update_layout(
    height=450,
    margin=dict(l=0, r=0, t=40, b=0),
    plot_bgcolor="#FAFAFA",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter"),
    title_font_color="#1B5E20",
    legend=dict(orientation="v", x=1.01),
)
st.plotly_chart(fig_scatter, use_container_width=True)

# ── Row 6: Crop averages heatmap ──────────────────────────────────────────────
st.markdown('<div class="section-header">🌡️ Average Parameter Values by Crop</div>', unsafe_allow_html=True)
crop_avg = df.groupby("label")[feature_cols].mean().round(2)
# Normalize per feature for better visual contrast
crop_avg_norm = (crop_avg - crop_avg.min()) / (crop_avg.max() - crop_avg.min())

fig_crop_heat = px.imshow(
    crop_avg_norm.T,
    x=crop_avg_norm.index.str.capitalize(),
    y=[c.capitalize() for c in feature_cols],
    text_auto=False,
    color_continuous_scale="YlGn",
    title="Normalized Average Parameter Values per Crop (0=lowest, 1=highest)",
    aspect="auto",
)
fig_crop_heat.update_layout(
    height=320,
    margin=dict(l=0, r=0, t=40, b=60),
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", size=11),
    title_font_color="#1B5E20",
    xaxis_tickangle=-35,
)
st.plotly_chart(fig_crop_heat, use_container_width=True)

# Tooltip table
with st.expander("View exact average values", expanded=False):
    st.dataframe(
        crop_avg.rename(columns=str.capitalize).rename(index=str.capitalize),
        use_container_width=True,
    )

# ── Row 7: Model performance ──────────────────────────────────────────────────
st.markdown('<div class="section-header">🏆 Model Performance Comparison</div>', unsafe_allow_html=True)
df_model = pd.DataFrame(MODEL_PERFORMANCE)

mp1, mp2 = st.columns(2, gap="large")

with mp1:
    # Grouped bar
    metrics = ["Accuracy", "Precision", "Recall", "F1_Score"]
    colors  = ["#81C784", "#4CAF50", "#388E3C", "#1B5E20", "#A5D6A7", "#66BB6A"]
    fig_models = go.Figure()
    for i, model in enumerate(df_model["Model"]):
        row = df_model[df_model["Model"] == model].iloc[0]
        fig_models.add_trace(go.Bar(
            name=model,
            x=metrics,
            y=[row[m] for m in metrics],
            marker_color=colors[i],
            text=[f"{row[m]:.1%}" for m in metrics],
            textposition="outside",
            textfont=dict(size=9),
        ))
    fig_models.update_layout(
        barmode="group",
        title="All Models — Accuracy / Precision / Recall / F1",
        height=380,
        margin=dict(l=0, r=0, t=40, b=0),
        legend=dict(orientation="h", yanchor="bottom", y=-0.4, xanchor="center", x=0.5, font=dict(size=9)),
        yaxis=dict(range=[0.88, 1.01], tickformat=".0%", gridcolor="#E8F5E9"),
        plot_bgcolor="#FAFAFA",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter"),
        title_font_color="#1B5E20",
    )
    st.plotly_chart(fig_models, use_container_width=True)

with mp2:
    # Radar comparison
    fig_radar_models = go.Figure()
    categories = ["Accuracy", "Precision", "Recall", "F1 Score"]
    radar_colors = ["#43A047", "#66BB6A", "#81C784", "#A5D6A7", "#1B5E20", "#2E7D32"]
    for i, (_, row) in enumerate(df_model.iterrows()):
        vals = [row["Accuracy"], row["Precision"], row["Recall"], row["F1_Score"]]
        fig_radar_models.add_trace(go.Scatterpolar(
            r=vals + [vals[0]],
            theta=categories + [categories[0]],
            name=row["Model"],
            line=dict(color=radar_colors[i], width=2),
            fill="toself",
            fillcolor=radar_colors[i] + "22",
        ))
    fig_radar_models.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0.88, 1.0], tickformat=".0%", gridcolor="#E8F5E9"),
            angularaxis=dict(gridcolor="#E8F5E9"),
            bgcolor="#FAFAFA",
        ),
        title="Radar — Model Comparison",
        showlegend=True,
        height=380,
        margin=dict(l=20, r=20, t=40, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter"),
        title_font_color="#1B5E20",
        legend=dict(font=dict(size=9), orientation="h", yanchor="bottom", y=-0.25, xanchor="center", x=0.5),
    )
    st.plotly_chart(fig_radar_models, use_container_width=True)

# Metric table
st.dataframe(
    df_model.style
        .format({"Accuracy": "{:.2%}", "Precision": "{:.2%}", "Recall": "{:.2%}", "F1_Score": "{:.2%}"})
        .background_gradient(cmap="Greens", subset=["Accuracy", "Precision", "Recall", "F1_Score"]),
    use_container_width=True,
    hide_index=True,
)

st.success(
    "✅ **Best Model:** Random Forest — **Accuracy: 98.86%**, F1: 98.86% | "
    "Trained on 2,200 records, 7 features, 22 crop classes"
)

# ── Footer ──────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div style="background:linear-gradient(135deg,#1B5E20,#2E7D32); color:#C8E6C9;
                text-align:center; padding:1rem; border-radius:10px; margin-top:1.5rem;
                font-size:0.8rem;">
    🌾 CropSense AI · Data Analytics Dashboard · 2,200 Records · 22 Crops · 7 Features
    </div>
    """,
    unsafe_allow_html=True,
)
