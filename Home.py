import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np

from utils.styles import load_css, PLOTLY_LAYOUT, COLORS
from utils.data_generator import (
    generate_member_data, load_co2_data, get_living_planet_index
)

st.set_page_config(
    page_title="Conservation Analytics · Arnaud Chacon",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_css()

# ── Sidebar ──────────────────────────────────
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

# ── Hero ─────────────────────────────────────
st.markdown("""
<div class="hero-section">
    <div class="hero-badge">Portfolio Project · Conservation NGO Role · HK & Indonesia</div>
    <h1 class="hero-title">The Data Behind<br><span class="hero-accent">Conservation</span></h1>
    <p class="hero-subtitle">
        An end-to-end analytics portfolio demonstrating CRM management, membership analytics,
        campaign performance reporting, and data operations — built specifically for a
        conservation NGO context.
    </p>
    <div class="hero-meta">
        <span>Arnaud Chacon</span>
        <span class="separator">·</span>
        <span>CRM & Data Analytics</span>
        <span class="separator">·</span>
        <span>Python · SQL · PowerBI</span>
    </div>
</div>
<div class="hero-divider"></div>
""", unsafe_allow_html=True)

# ── Load data ─────────────────────────────────
members = generate_member_data()
lpi     = get_living_planet_index()

# Key metrics
active_members   = members[members["active"]].shape[0]
total_revenue    = (members[members["active"]]["monthly_amount"].sum() * 12) / 1_000_000
avg_gift         = members[members["active"]]["monthly_amount"].mean()
lpi_decline      = round(100 - lpi.iloc[-1]["lpi"], 1)

# ── KPI row ──────────────────────────────────
st.markdown("""
<div style="margin-bottom:0.5rem; font-size:0.72rem; font-weight:700;
            text-transform:uppercase; letter-spacing:0.1em; color:#10B981;">
    Key Metrics
</div>""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("Active Members", f"{active_members:,}", delta="+12% YoY")
with c2:
    st.metric("Annual Revenue", f"HK${total_revenue:.1f}M", delta="+8.4% YoY")
with c3:
    st.metric("Avg Monthly Gift", f"HK${avg_gift:.0f}", delta="+3.2% vs last year")
with c4:
    st.metric("Wildlife Decline Since 1970", f"−{lpi_decline:.0f}%",
              delta="68% global average", delta_color="inverse")

st.markdown("<div style='height:2rem'></div>", unsafe_allow_html=True)

# ── Two-column layout: LPI trend + Member growth ──
col_left, col_right = st.columns(2, gap="medium")

with col_left:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Living Planet Index 1970 – 2022</div>
        <div class="chart-subtitle">
            Average change in vertebrate wildlife populations · Baseline 1970 = 100
            · Source: WWF Living Planet Report
        </div>
    </div>
    """, unsafe_allow_html=True)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=lpi["year"], y=lpi["lpi"],
        mode="lines",
        line=dict(color=COLORS["green"], width=2.5),
        fill="tozeroy",
        fillcolor="rgba(16,185,129,0.08)",
        name="LPI",
        hovertemplate="<b>%{x}</b><br>LPI: %{y:.1f}<extra></extra>",
    ))
    fig.add_hline(y=100, line_dash="dot", line_color="#374151", line_width=1)
    fig.add_annotation(x=1972, y=103, text="Baseline (1970)", showarrow=False,
                       font=dict(color="#6B7280", size=10))
    fig.add_annotation(x=2022, y=lpi.iloc[-1]["lpi"] - 5,
                       text=f"<b>{lpi.iloc[-1]['lpi']:.0f}</b>",
                       showarrow=False, font=dict(color=COLORS["green"], size=13))

    layout = dict(**PLOTLY_LAYOUT)
    layout["height"] = 280
    layout["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="Index (1970=100)", range=[0, 115])
    fig.update_layout(**layout)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

with col_right:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Membership Growth 2015 – 2024</div>
        <div class="chart-subtitle">
            Cumulative active members by market · Synthetic data — anonymized
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Cumulative growth by year and market
    active_m = members[members["active"]].copy()
    growth = (
        active_m.groupby(["join_year", "market"])
        .size()
        .reset_index(name="new_members")
    )
    growth = growth.pivot(index="join_year", columns="market", values="new_members").fillna(0)
    growth = growth.cumsum()

    fig2 = go.Figure()
    for mkt, color in [("Hong Kong", COLORS["green"]), ("Indonesia", COLORS["blue"])]:
        if mkt in growth.columns:
            fig2.add_trace(go.Scatter(
                x=growth.index, y=growth[mkt],
                mode="lines+markers",
                name=mkt,
                line=dict(color=color, width=2.5),
                marker=dict(size=5),
                fill="tozeroy",
                fillcolor=f"rgba({','.join(str(int(color.lstrip('#')[i:i+2], 16)) for i in (0,2,4))},0.07)",
                hovertemplate=f"<b>%{{x}}</b><br>{mkt}: %{{y:,}}<extra></extra>",
            ))

    layout2 = dict(**PLOTLY_LAYOUT)
    layout2["height"] = 280
    layout2["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                              yanchor="bottom", y=1.02, xanchor="right", x=1)
    fig2.update_layout(**layout2)
    st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})

# ── Insight box ──────────────────────────────
st.markdown("""
<div class="insight-box">
    <strong>Key data story:</strong> While global wildlife populations have declined by ~69% since 1970,
    conservation NGO membership in Asia-Pacific has grown steadily — demonstrating that
    <strong>data-driven fundraising and strong supporter relationships translate directly into mission impact.</strong>
    The pages below break down the analytics behind that story.
</div>
""", unsafe_allow_html=True)

# ── Navigation cards ──────────────────────────
st.markdown("""
<div class="section-header">
    <div class="section-tag">Explore</div>
    <h2 class="section-title">Dashboard Sections</h2>
</div>
<div class="nav-grid">
    <div class="nav-card">
        <div class="nav-card-icon">🌍</div>
        <div class="nav-card-title">Environmental Reality</div>
        <div class="nav-card-desc">
            Real global environmental data — CO₂ trends, biodiversity loss, deforestation,
            and ocean health. The mission context.
        </div>
    </div>
    <div class="nav-card">
        <div class="nav-card-icon">👥</div>
        <div class="nav-card-title">Membership Analytics</div>
        <div class="nav-card-desc">
            CRM-style analysis of 8,500+ member records — retention cohorts, donor lifetime value,
            geographic splits, and acquisition funnels.
        </div>
    </div>
    <div class="nav-card">
        <div class="nav-card-icon">📊</div>
        <div class="nav-card-title">Campaign Performance</div>
        <div class="nav-card-desc">
            Fundraising campaign analytics — channel attribution, A/B insights,
            ROI by campaign type, and conversion funnel analysis.
        </div>
    </div>
    <div class="nav-card">
        <div class="nav-card-icon">⚙️</div>
        <div class="nav-card-title">Data Operations</div>
        <div class="nav-card-desc">
            The operational layer — data quality metrics, deduplication impact,
            payment reconciliation dashboards, and ETL workflow monitoring.
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Tech stack ───────────────────────────────
st.markdown("<div style='height:2rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="display:flex; align-items:center; gap:0.5rem; flex-wrap:wrap;">
    <span style="font-size:0.75rem; color:#4B5563; font-weight:600; margin-right:0.25rem;">
        BUILT WITH
    </span>
    <span class="tag green">Python</span>
    <span class="tag green">Streamlit</span>
    <span class="tag blue">Plotly</span>
    <span class="tag blue">Pandas</span>
    <span class="tag blue">NumPy</span>
    <span class="tag amber">Our World in Data</span>
    <span class="tag amber">WWF Living Planet Report</span>
</div>
""", unsafe_allow_html=True)
