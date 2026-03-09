import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np

from utils.styles import load_css, PLOTLY_LAYOUT, COLORS
from utils.data_generator import generate_campaign_data

st.set_page_config(
    page_title="Campaign Performance · Conservation Analytics",
    page_icon="📊", layout="wide", initial_sidebar_state="expanded"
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
        All campaign data is <strong style="color:#6B7280">synthetic & anonymized</strong>
    </div>
    """, unsafe_allow_html=True)

# ── Header ────────────────────────────────────
st.markdown("""
<div class="section-header">
    <div class="section-tag">Chapter 3 · Synthetic Data</div>
    <h2 class="section-title">Campaign Performance</h2>
    <p class="section-desc">
        Fundraising campaign analytics — channel attribution, ROI by campaign type,
        conversion funnels, and year-over-year performance. The marketing intelligence
        layer that drives member acquisition.
    </p>
</div>
<div class="hero-divider"></div>
""", unsafe_allow_html=True)

# ── Load + filter ─────────────────────────────
df = generate_campaign_data()

with st.expander("Filters", expanded=False):
    f1, f2 = st.columns(2)
    with f1:
        year_sel = st.multiselect("Year", [2022, 2023, 2024], default=[2022, 2023, 2024])
    with f2:
        type_sel = st.multiselect("Campaign Type", df["campaign_type"].unique().tolist(),
                                   default=df["campaign_type"].unique().tolist())

df_f = df[df["year"].isin(year_sel) & df["campaign_type"].isin(type_sel)]

# ── KPIs ──────────────────────────────────────
st.markdown("""
<div style="margin-bottom:0.5rem; font-size:0.72rem; font-weight:700;
            text-transform:uppercase; letter-spacing:0.1em; color:#10B981;">
    Campaign KPIs
</div>""", unsafe_allow_html=True)

k1, k2, k3, k4, k5 = st.columns(5)
with k1: st.metric("Total Campaigns",  f"{len(df_f):,}")
with k2: st.metric("Total Revenue",    f"HK${df_f['revenue'].sum()/1e6:.1f}M")
with k3: st.metric("Total Sent",       f"{df_f['sent'].sum()/1e6:.2f}M")
with k4:
    avg_conv = df_f["conv_rate"].mean() * 100
    st.metric("Avg Conversion Rate", f"{avg_conv:.2f}%")
with k5:
    avg_roi = df_f["roi"].mean() * 100
    st.metric("Avg ROI", f"{avg_roi:.0f}%")

st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

# ── Row 1: Revenue by type + Channel breakdown ──
col1, col2 = st.columns([3, 2], gap="medium")

with col1:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Revenue by Campaign Type</div>
        <div class="chart-subtitle">Grouped by year · HK$ · Synthetic data</div>
    </div>
    """, unsafe_allow_html=True)

    rev_type = (
        df_f.groupby(["campaign_type", "year"])["revenue"]
        .sum().reset_index()
    )
    type_colors = {
        "Emergency Appeal":      COLORS["red"],
        "Monthly Upgrade":       COLORS["green"],
        "New Member Drive":      COLORS["blue"],
        "Legacy Giving":         COLORS["purple"],
        "Corporate Partnership": COLORS["amber"],
        "Year-End Appeal":       COLORS["cyan"],
    }

    fig_rev = go.Figure()
    for yr, opacity in [(2022, 0.5), (2023, 0.7), (2024, 0.95)]:
        sub = rev_type[rev_type["year"] == yr]
        if sub.empty:
            continue
        fig_rev.add_trace(go.Bar(
            name=str(yr),
            x=sub["campaign_type"],
            y=sub["revenue"],
            marker_color=[type_colors.get(t, COLORS["muted"]) for t in sub["campaign_type"]],
            opacity=opacity,
            hovertemplate="<b>%{x}</b><br>" + str(yr) + ": HK$%{y:,.0f}<extra></extra>",
        ))

    layout_rev = dict(**PLOTLY_LAYOUT, height=310, barmode="group")
    layout_rev["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="Revenue (HK$)")
    layout_rev["xaxis"] = dict(**PLOTLY_LAYOUT["xaxis"], tickangle=-15)
    layout_rev["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                                 yanchor="bottom", y=1.02, xanchor="right", x=1)
    fig_rev.update_layout(**layout_rev)
    st.plotly_chart(fig_rev, use_container_width=True, config={"displayModeBar": False})

with col2:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Channel Share of Revenue</div>
        <div class="chart-subtitle">All years · by acquisition channel</div>
    </div>
    """, unsafe_allow_html=True)

    ch_rev = df_f.groupby("channel")["revenue"].sum().sort_values(ascending=False)
    fig_ch = go.Figure(go.Pie(
        labels=ch_rev.index,
        values=ch_rev.values,
        hole=0.6,
        marker=dict(colors=[COLORS["green"], COLORS["blue"], COLORS["amber"],
                             COLORS["purple"], COLORS["cyan"]]),
        textinfo="label+percent",
        textfont=dict(color="#E5E7EB", size=11),
        hovertemplate="<b>%{label}</b><br>HK$%{value:,.0f}<br>%{percent}<extra></extra>",
    ))
    total_rev = df_f["revenue"].sum()
    fig_ch.add_annotation(
        text=f"<b>HK${total_rev/1e6:.1f}M</b><br><span>Total</span>",
        x=0.5, y=0.5, showarrow=False, font=dict(size=15, color="#F9FAFB"),
    )
    layout_ch = dict(**PLOTLY_LAYOUT, height=310, showlegend=False)
    fig_ch.update_layout(**layout_ch)
    st.plotly_chart(fig_ch, use_container_width=True, config={"displayModeBar": False})

# ── Row 2: Conversion funnel + ROI scatter ────
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
col3, col4 = st.columns(2, gap="medium")

with col3:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Average Campaign Conversion Funnel</div>
        <div class="chart-subtitle">
            Sent → Opened → Clicked → Converted · across all campaigns
        </div>
    </div>
    """, unsafe_allow_html=True)

    funnel_stages = ["Sent", "Opened", "Clicked", "Converted"]
    funnel_vals = [
        df_f["sent"].sum(),
        df_f["opens"].sum(),
        df_f["clicks"].sum(),
        df_f["conversions"].sum(),
    ]
    funnel_pcts = [100, funnel_vals[1]/funnel_vals[0]*100,
                   funnel_vals[2]/funnel_vals[0]*100,
                   funnel_vals[3]/funnel_vals[0]*100]

    fig_funnel = go.Figure(go.Funnel(
        y=funnel_stages,
        x=funnel_vals,
        textinfo="value+percent initial",
        textfont=dict(color="#F9FAFB", size=12),
        connector=dict(line=dict(color="#1E2A3B", width=2)),
        marker=dict(color=[COLORS["blue"], COLORS["cyan"],
                            COLORS["green"], COLORS["amber"]]),
        hovertemplate="<b>%{y}</b><br>%{x:,.0f} (%{percentInitial})<extra></extra>",
    ))
    layout_funnel = dict(**PLOTLY_LAYOUT, height=290)
    layout_funnel["margin"] = dict(l=80, r=0, t=10, b=0)
    fig_funnel.update_layout(**layout_funnel)
    st.plotly_chart(fig_funnel, use_container_width=True, config={"displayModeBar": False})

with col4:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Campaign ROI vs Conversion Rate</div>
        <div class="chart-subtitle">
            Bubble size = revenue · colored by campaign type
        </div>
    </div>
    """, unsafe_allow_html=True)

    fig_scatter = go.Figure()
    for ct in df_f["campaign_type"].unique():
        sub = df_f[df_f["campaign_type"] == ct]
        fig_scatter.add_trace(go.Scatter(
            x=sub["conv_rate"] * 100,
            y=sub["roi"] * 100,
            mode="markers",
            name=ct,
            marker=dict(
                size=np.sqrt(sub["revenue"] / 500).clip(5, 25),
                color=type_colors.get(ct, COLORS["muted"]),
                opacity=0.8,
                line=dict(width=1, color="#1E2A3B"),
            ),
            hovertemplate=(
                f"<b>{ct}</b><br>"
                "Conv: %{x:.2f}%<br>ROI: %{y:.0f}%<extra></extra>"
            ),
        ))

    layout_sc = dict(**PLOTLY_LAYOUT, height=290)
    layout_sc["xaxis"] = dict(**PLOTLY_LAYOUT["xaxis"], title="Conversion Rate (%)")
    layout_sc["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="ROI (%)")
    layout_sc["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="v",
                                yanchor="top", y=1, xanchor="left", x=0,
                                font=dict(size=9))
    fig_scatter.update_layout(**layout_sc)
    st.plotly_chart(fig_scatter, use_container_width=True, config={"displayModeBar": False})

# ── YoY performance trend ─────────────────────
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="chart-card">
    <div class="chart-title">Quarterly Revenue & Conversion Rate Trend</div>
    <div class="chart-subtitle">
        Dual-axis: total revenue (bars) and avg conversion rate (line) · All channels
    </div>
</div>
""", unsafe_allow_html=True)

qt = (
    df_f.groupby(["year", "quarter"])
    .agg(revenue=("revenue", "sum"), conv_rate=("conv_rate", "mean"))
    .reset_index()
)
qt["period"] = qt["year"].astype(str) + " Q" + qt["quarter"].astype(str)

fig_trend = go.Figure()
fig_trend.add_trace(go.Bar(
    x=qt["period"], y=qt["revenue"],
    name="Revenue",
    marker_color=COLORS["green"], opacity=0.8,
    hovertemplate="<b>%{x}</b><br>Revenue: HK$%{y:,.0f}<extra></extra>",
    yaxis="y1",
))
fig_trend.add_trace(go.Scatter(
    x=qt["period"], y=qt["conv_rate"] * 100,
    name="Conv. Rate",
    mode="lines+markers",
    line=dict(color=COLORS["amber"], width=2.5),
    marker=dict(size=7),
    hovertemplate="<b>%{x}</b><br>Conv: %{y:.3f}%<extra></extra>",
    yaxis="y2",
))

layout_trend = dict(**PLOTLY_LAYOUT, height=300)
layout_trend["yaxis"]  = dict(**PLOTLY_LAYOUT["yaxis"], title="Revenue (HK$)")
layout_trend["yaxis2"] = dict(
    title="Conversion Rate (%)",
    overlaying="y", side="right",
    tickfont=dict(color="#6B7280", size=11),
    title_font=dict(color="#9CA3AF"),
    gridcolor="rgba(0,0,0,0)",
    zeroline=False,
)
layout_trend["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                               yanchor="bottom", y=1.02, xanchor="right", x=1)
layout_trend["xaxis"] = dict(**PLOTLY_LAYOUT["xaxis"], tickangle=-30)
fig_trend.update_layout(**layout_trend)
st.plotly_chart(fig_trend, use_container_width=True, config={"displayModeBar": False})

st.markdown("""
<div class="insight-box">
    <strong>Key finding:</strong> Emergency Appeals consistently deliver the highest conversion rates
    but lowest ROI, while Monthly Upgrade campaigns generate the highest lifetime value per convert.
    <strong>Telefundraising</strong> shows the highest cost-per-convert but best long-term
    retention — a critical data story for fundraising strategy decisions.
</div>
""", unsafe_allow_html=True)
