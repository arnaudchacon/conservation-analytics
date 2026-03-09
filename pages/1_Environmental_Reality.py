import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

from utils.styles import load_css, PLOTLY_LAYOUT, COLORS
from utils.data_generator import (
    load_co2_data, get_living_planet_index, get_iucn_stats,
    get_forest_data, get_ocean_health
)

st.set_page_config(
    page_title="Environmental Reality · Conservation Analytics",
    page_icon="🌍", layout="wide", initial_sidebar_state="expanded"
)
load_css()

# ── Sidebar ───────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding: 0 0.5rem 1.5rem;">
        <div style="font-size:1.2rem; font-weight:700; color:#F9FAFB; margin-bottom:0.2rem;">
            🌿 Conservation<br>Analytics
        </div>
        <div style="font-size:0.78rem; color:#6B7280;">by Arnaud Chacon</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('<div class="sidebar-label">Dashboard</div>', unsafe_allow_html=True)
    st.page_link("Home.py",                                    label="Overview",                icon="🏠")
    st.page_link("pages/1_Environmental_Reality.py",           label="Environmental Reality",   icon="🌍")
    st.page_link("pages/2_Membership_Analytics.py",            label="Membership Analytics",    icon="👥")
    st.page_link("pages/3_Campaign_Performance.py",            label="Campaign Performance",    icon="📊")
    st.page_link("pages/4_Data_Operations.py",                 label="Data Operations",         icon="⚙️")
    st.page_link("pages/5_About.py",                           label="About this project",      icon="👤")
    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.75rem; color:#4B5563; padding: 0 0.5rem; line-height:1.6;">
        Environmental data: <strong style="color:#6B7280">Our World in Data / WWF</strong><br>
        CRM data: <strong style="color:#6B7280">Synthetic — anonymized</strong>
    </div>
    """, unsafe_allow_html=True)

# ── Header ────────────────────────────────────
st.markdown("""
<div class="section-header">
    <div class="section-tag">Chapter 1 · Real Data</div>
    <h2 class="section-title">Environmental Reality</h2>
    <p class="section-desc">
        The mission context. Real global environmental data showing why conservation work matters —
        and what's at stake for the communities an environmental NGO serves.
    </p>
</div>
<div class="hero-divider"></div>
""", unsafe_allow_html=True)

# ── Load data ─────────────────────────────────
lpi      = get_living_planet_index()
iucn     = get_iucn_stats()
forest   = get_forest_data()
ocean    = get_ocean_health()

with st.spinner("Loading environmental data from Our World in Data…"):
    co2_raw = load_co2_data()

# Filter CO2 data
focus_countries = ["World", "China", "United States", "European Union (27)", "Indonesia"]
co2 = co2_raw[
    co2_raw["country"].isin(focus_countries) &
    (co2_raw["year"] >= 1970) &
    (co2_raw["year"] <= 2022)
].dropna(subset=["co2"])

# ── KPI row ───────────────────────────────────
st.markdown("""
<div style="margin-bottom:0.5rem; font-size:0.72rem; font-weight:700;
            text-transform:uppercase; letter-spacing:0.1em; color:#10B981;">
    Global Indicators
</div>""", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.metric("Wildlife Population Decline", "−69%", delta="since 1970", delta_color="inverse")
with k2:
    world_co2 = co2[co2["country"] == "World"].sort_values("year").iloc[-1]["co2"]
    st.metric("Global CO₂ Emissions", f"{world_co2/1000:.1f} Gt", delta="2022")
with k3:
    st.metric("Species Threatened", f"{iucn['Threatened'].sum():,}", delta="IUCN Red List 2023")
with k4:
    st.metric("Indonesia Forest Loss", "~1.1M ha", delta="2022 (primary forest)")

st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

# ── Section 1: LPI ────────────────────────────
st.markdown("""
<div class="chart-card">
    <div class="chart-title">Living Planet Index 1970–2022</div>
    <div class="chart-subtitle">
        Average change in monitored vertebrate wildlife populations · Baseline 1970 = 100
        · Source: WWF Living Planet Report 2022
    </div>
</div>
""", unsafe_allow_html=True)

fig_lpi = go.Figure()
fig_lpi.add_trace(go.Scatter(
    x=lpi["year"], y=lpi["lpi"],
    mode="lines", name="LPI",
    line=dict(color=COLORS["green"], width=3),
    fill="tozeroy", fillcolor="rgba(16,185,129,0.08)",
    hovertemplate="<b>%{x}</b><br>Index: %{y:.1f}<extra></extra>",
))
# Annotate key milestones
milestones = {1992: "Earth Summit", 2002: "Johannesburg Summit", 2015: "Paris Agreement"}
for yr, label in milestones.items():
    row = lpi[lpi["year"] == yr].iloc[0]
    fig_lpi.add_vline(x=yr, line_dash="dot", line_color="#374151", line_width=1)
    fig_lpi.add_annotation(
        x=yr, y=row["lpi"] + 8, text=label, showarrow=False,
        font=dict(color="#6B7280", size=9), textangle=-35
    )

fig_lpi.add_hline(y=100, line_dash="dash", line_color="#374151", line_width=1,
                  annotation_text="Baseline", annotation_font_color="#6B7280",
                  annotation_font_size=10)

layout = dict(**PLOTLY_LAYOUT, height=320)
layout["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="Index (1970=100)", range=[0, 115])
fig_lpi.update_layout(**layout)
st.plotly_chart(fig_lpi, use_container_width=True, config={"displayModeBar": False})

st.markdown("""
<div class="warning-box">
    <strong>69% average decline</strong> in wildlife populations between 1970 and 2022.
    Freshwater species (-83%) and tropical regions (-94%) show the steepest losses.
    Conservation NGO work — funded by members tracked in CRM systems — is a primary response to this crisis.
</div>
""", unsafe_allow_html=True)

# ── Section 2: CO2 ────────────────────────────
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
col1, col2 = st.columns([3, 2], gap="medium")

with col1:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">CO₂ Emissions by Region 1970–2022</div>
        <div class="chart-subtitle">Million tonnes · Source: Our World in Data (OWID)</div>
    </div>
    """, unsafe_allow_html=True)

    fig_co2 = go.Figure()
    color_map = {
        "World": COLORS["muted"],
        "China": COLORS["red"],
        "United States": COLORS["blue"],
        "European Union (27)": COLORS["amber"],
        "Indonesia": COLORS["green"],
    }
    for country in focus_countries:
        sub = co2[co2["country"] == country].sort_values("year")
        if sub.empty:
            continue
        fig_co2.add_trace(go.Scatter(
            x=sub["year"], y=sub["co2"],
            mode="lines", name=country,
            line=dict(color=color_map.get(country, "#9CA3AF"), width=2 if country != "World" else 1.5,
                      dash="dot" if country == "World" else "solid"),
            hovertemplate=f"<b>{country}</b><br>%{{x}}: %{{y:,.0f}} Mt<extra></extra>",
        ))

    layout_co2 = dict(**PLOTLY_LAYOUT, height=320)
    layout_co2["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="CO₂ (Mt)")
    layout_co2["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="v",
                                 yanchor="top", y=1, xanchor="left", x=0)
    fig_co2.update_layout(**layout_co2)
    st.plotly_chart(fig_co2, use_container_width=True, config={"displayModeBar": False})

with col2:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">IUCN Red List — Species at Risk</div>
        <div class="chart-subtitle">% threatened by taxon group · Source: IUCN 2023-1</div>
    </div>
    """, unsafe_allow_html=True)

    iucn_sorted = iucn.sort_values("Pct_Threatened", ascending=True)
    fig_iucn = go.Figure(go.Bar(
        x=iucn_sorted["Pct_Threatened"],
        y=iucn_sorted["Group"],
        orientation="h",
        marker=dict(
            color=iucn_sorted["Pct_Threatened"],
            colorscale=[[0, "#1E3A2F"], [0.5, COLORS["green"]], [1, COLORS["red"]]],
            showscale=False,
        ),
        text=[f"{v:.1f}%" for v in iucn_sorted["Pct_Threatened"]],
        textposition="outside",
        textfont=dict(color="#9CA3AF", size=11),
        hovertemplate="<b>%{y}</b><br>Threatened: %{x:.1f}%<extra></extra>",
    ))
    layout_iucn = dict(**PLOTLY_LAYOUT, height=320)
    layout_iucn["xaxis"] = dict(**PLOTLY_LAYOUT["xaxis"], title="% Threatened", range=[0, 50])
    layout_iucn["margin"] = dict(l=0, r=60, t=10, b=0)
    fig_iucn.update_layout(**layout_iucn)
    st.plotly_chart(fig_iucn, use_container_width=True, config={"displayModeBar": False})

# ── Section 3: Forest + Ocean ─────────────────
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
col3, col4 = st.columns(2, gap="medium")

with col3:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Indonesia Primary Forest Loss 2002–2022</div>
        <div class="chart-subtitle">
            Thousand hectares per year · Source: Global Forest Watch
        </div>
    </div>
    """, unsafe_allow_html=True)

    fig_forest = go.Figure()
    fig_forest.add_trace(go.Bar(
        x=forest["year"], y=forest["indonesia_kha"],
        name="Indonesia",
        marker=dict(color=COLORS["amber"], opacity=0.85),
        hovertemplate="<b>%{x}</b><br>Loss: %{y:,} kha<extra></extra>",
    ))
    # Trend line
    z = np.polyfit(forest["year"], forest["indonesia_kha"], 1)
    p = np.poly1d(z)
    fig_forest.add_trace(go.Scatter(
        x=forest["year"], y=p(forest["year"]),
        mode="lines", name="Trend",
        line=dict(color=COLORS["green"], width=2, dash="dot"),
        hovertemplate="Trend: %{y:,.0f}<extra></extra>",
    ))
    layout_f = dict(**PLOTLY_LAYOUT, height=280)
    layout_f["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="kha")
    layout_f["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                               yanchor="bottom", y=1.02, xanchor="right", x=1)
    fig_forest.update_layout(**layout_f)
    st.plotly_chart(fig_forest, use_container_width=True, config={"displayModeBar": False})

with col4:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Ocean Health Index — Global vs Hong Kong</div>
        <div class="chart-subtitle">
            Score 0–100 · Source: Ocean Health Index 2012–2022
        </div>
    </div>
    """, unsafe_allow_html=True)

    fig_ocean = go.Figure()
    for col_name, label, color in [
        ("global_ohi", "Global", COLORS["blue"]),
        ("hk_ohi", "Hong Kong", COLORS["cyan"]),
    ]:
        fig_ocean.add_trace(go.Scatter(
            x=ocean["year"], y=ocean[col_name],
            mode="lines+markers", name=label,
            line=dict(color=color, width=2.5),
            marker=dict(size=6),
            hovertemplate=f"<b>{label}</b><br>%{{x}}: %{{y:.1f}}<extra></extra>",
        ))
    layout_o = dict(**PLOTLY_LAYOUT, height=280)
    layout_o["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="OHI Score", range=[58, 70])
    layout_o["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                               yanchor="bottom", y=1.02, xanchor="right", x=1)
    fig_ocean.update_layout(**layout_o)
    st.plotly_chart(fig_ocean, use_container_width=True, config={"displayModeBar": False})

# ── Final insight ─────────────────────────────
st.markdown("""
<div class="insight-box">
    <strong>Why this matters for a data analyst at a conservation NGO:</strong> Every KPI above
    is driven by field programs funded through membership income. Ensuring the <em>data accuracy</em>
    of that membership database — clean records, timely reconciliations, reliable dashboards —
    directly translates into <strong>conservation outcomes on the ground.</strong>
</div>
""", unsafe_allow_html=True)
