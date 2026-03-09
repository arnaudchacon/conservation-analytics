import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

from utils.styles import load_css, PLOTLY_LAYOUT, COLORS
from utils.data_generator import generate_member_data, generate_cohort_retention

st.set_page_config(
    page_title="Membership Analytics · Conservation Analytics",
    page_icon="👥", layout="wide", initial_sidebar_state="expanded"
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
        All membership data is <strong style="color:#6B7280">synthetic & anonymized</strong><br>
        Modelled on typical conservation NGO patterns
    </div>
    """, unsafe_allow_html=True)

# ── Header ────────────────────────────────────
st.markdown("""
<div class="section-header">
    <div class="section-tag">Chapter 2 · Synthetic Data</div>
    <h2 class="section-title">Membership Analytics</h2>
    <p class="section-desc">
        CRM-style analysis of 8,500+ member records across Hong Kong and Indonesia.
        Retention cohorts, donor lifetime value, acquisition channels, and geographic splits —
        the core analytics of a conservation membership database.
    </p>
</div>
<div class="hero-divider"></div>
""", unsafe_allow_html=True)

# ── Load data ─────────────────────────────────
members = generate_member_data()
cohorts = generate_cohort_retention()

active   = members[members["active"]]
inactive = members[~members["active"]]

# ── Filters ───────────────────────────────────
with st.expander("Filters", expanded=False):
    f1, f2 = st.columns(2)
    with f1:
        market_filter = st.multiselect("Market", ["Hong Kong", "Indonesia"],
                                       default=["Hong Kong", "Indonesia"])
    with f2:
        year_filter = st.slider("Join year range", 2015, 2024, (2015, 2024))

filtered = members[
    members["market"].isin(market_filter) &
    members["join_year"].between(*year_filter)
]
filtered_active = filtered[filtered["active"]]

# ── KPIs ──────────────────────────────────────
st.markdown("""
<div style="margin-bottom:0.5rem; font-size:0.72rem; font-weight:700;
            text-transform:uppercase; letter-spacing:0.1em; color:#10B981;">
    Membership KPIs
</div>""", unsafe_allow_html=True)

k1, k2, k3, k4, k5 = st.columns(5)
total_members    = len(filtered)
active_count     = len(filtered_active)
retention_rate   = active_count / total_members * 100
avg_monthly      = filtered_active["monthly_amount"].mean()
avg_tenure       = filtered_active["tenure_years"].mean()
monthly_revenue  = filtered_active["monthly_amount"].sum()
upgraded_pct     = filtered_active["upgraded"].mean() * 100

with k1: st.metric("Total Members",   f"{total_members:,}")
with k2: st.metric("Active",          f"{active_count:,}", delta=f"{retention_rate:.1f}% retention")
with k3: st.metric("Avg Monthly Gift",f"HK${avg_monthly:.0f}")
with k4: st.metric("Avg Tenure",      f"{avg_tenure:.1f} yrs")
with k5: st.metric("Monthly Revenue", f"HK${monthly_revenue/1000:.0f}K")

st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

# ── Row 1: Acquisition by channel + Market split ──
col1, col2 = st.columns([3, 2], gap="medium")

with col1:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">New Member Acquisition by Channel 2015–2024</div>
        <div class="chart-subtitle">Active members only · stacked by acquisition channel</div>
    </div>
    """, unsafe_allow_html=True)

    ch_year = (
        filtered_active.groupby(["join_year", "channel"])
        .size().reset_index(name="count")
    )
    ch_pivot = ch_year.pivot(index="join_year", columns="channel", values="count").fillna(0)

    channel_colors = {
        "Direct Mail":         COLORS["green"],
        "Online":              COLORS["blue"],
        "Telefundraising":     COLORS["amber"],
        "Event":               COLORS["purple"],
        "Referral":            COLORS["cyan"],
        "Corporate":           "#EC4899",
    }

    fig_ch = go.Figure()
    for ch in ch_pivot.columns:
        fig_ch.add_trace(go.Bar(
            x=ch_pivot.index, y=ch_pivot[ch],
            name=ch,
            marker_color=channel_colors.get(ch, COLORS["muted"]),
            hovertemplate=f"<b>{ch}</b><br>%{{x}}: %{{y:,}}<extra></extra>",
        ))

    layout_ch = dict(**PLOTLY_LAYOUT, height=300, barmode="stack")
    layout_ch["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="New Members")
    layout_ch["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                                yanchor="bottom", y=1.02, xanchor="right", x=1)
    fig_ch.update_layout(**layout_ch)
    st.plotly_chart(fig_ch, use_container_width=True, config={"displayModeBar": False})

with col2:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Active Members by Market</div>
        <div class="chart-subtitle">Current portfolio split</div>
    </div>
    """, unsafe_allow_html=True)

    mkt_counts = filtered_active["market"].value_counts()
    fig_mkt = go.Figure(go.Pie(
        labels=mkt_counts.index,
        values=mkt_counts.values,
        hole=0.65,
        marker=dict(colors=[COLORS["green"], COLORS["blue"]]),
        textinfo="label+percent",
        textfont=dict(color="#E5E7EB", size=12),
        hovertemplate="<b>%{label}</b><br>%{value:,} members<br>%{percent}<extra></extra>",
    ))
    fig_mkt.add_annotation(
        text=f"<b>{active_count:,}</b><br><span style='font-size:10px'>Active</span>",
        x=0.5, y=0.5, showarrow=False,
        font=dict(size=18, color="#F9FAFB"),
    )
    layout_mkt = dict(**PLOTLY_LAYOUT, height=300, showlegend=False)
    fig_mkt.update_layout(**layout_mkt)
    st.plotly_chart(fig_mkt, use_container_width=True, config={"displayModeBar": False})

# ── Row 2: Cohort retention heatmap ───────────
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="chart-card">
    <div class="chart-title">Cohort Retention Analysis — Month-on-Month</div>
    <div class="chart-subtitle">
        Percentage of original cohort still active N months after joining ·
        Standard CRM retention tracking · Synthetic data
    </div>
</div>
""", unsafe_allow_html=True)

cohort_pivot = cohorts.pivot(index="cohort", columns="month", values="retention")
z_vals  = (cohort_pivot.values * 100).tolist()
x_labels = [f"M{m}" for m in cohort_pivot.columns]
y_labels = [str(c) for c in cohort_pivot.index]

fig_cohort = go.Figure(go.Heatmap(
    z=z_vals,
    x=x_labels,
    y=y_labels,
    colorscale=[
        [0.0,  "#1A0A0A"], [0.3, "#7F1D1D"], [0.5,  "#B45309"],
        [0.7,  "#065F46"], [1.0, "#10B981"],
    ],
    zmin=0, zmax=100,
    text=[[f"{v:.0f}%" for v in row] for row in z_vals],
    texttemplate="%{text}",
    textfont=dict(size=10, color="white"),
    hovertemplate="<b>%{y} cohort, Month %{x}</b><br>Retention: %{z:.1f}%<extra></extra>",
    colorbar=dict(
        title=dict(text="Retention %", font=dict(color="#9CA3AF", size=11)),
        tickfont=dict(color="#9CA3AF"),
        bgcolor="rgba(0,0,0,0)",
        bordercolor="#1E2A3B",
    ),
))
layout_hm = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#9CA3AF", size=11),
    height=260,
    margin=dict(l=0, r=0, t=10, b=0),
    xaxis=dict(tickfont=dict(color="#6B7280", size=10), side="bottom"),
    yaxis=dict(tickfont=dict(color="#6B7280", size=11)),
)
fig_cohort.update_layout(**layout_hm)
st.plotly_chart(fig_cohort, use_container_width=True, config={"displayModeBar": False})

st.markdown("""
<div class="insight-box">
    <strong>Improving trend:</strong> 2022 and 2023 cohorts show stronger early retention
    (M1–M6) vs 2019–2020 cohorts, suggesting improved onboarding and communication flows.
    A key area where CRM data analysis directly improves fundraising outcomes.
</div>
""", unsafe_allow_html=True)

# ── Row 3: LTV + Payment methods ──────────────
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
col3, col4 = st.columns(2, gap="medium")

with col3:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Donor Lifetime Value Distribution</div>
        <div class="chart-subtitle">
            Annual value segments · HK$ equivalent · Active members
        </div>
    </div>
    """, unsafe_allow_html=True)

    bins = [0, 2400, 6000, 12000, 30000, 999999]
    labels = ["< HK$2.4K", "HK$2.4–6K", "HK$6–12K", "HK$12–30K", "> HK$30K"]
    filtered_active = filtered_active.copy()
    filtered_active["ltv_segment"] = pd.cut(
        filtered_active["annual_value"], bins=bins, labels=labels
    )
    ltv_counts = filtered_active["ltv_segment"].value_counts().reindex(labels)

    fig_ltv = go.Figure(go.Bar(
        x=labels, y=ltv_counts.values,
        marker=dict(
            color=[COLORS["muted"], COLORS["blue"], COLORS["green"],
                   COLORS["amber"], COLORS["purple"]],
            opacity=0.9,
        ),
        text=[f"{v:,}" for v in ltv_counts.values],
        textposition="outside",
        textfont=dict(color="#9CA3AF", size=11),
        hovertemplate="<b>%{x}</b><br>Members: %{y:,}<extra></extra>",
    ))
    layout_ltv = dict(**PLOTLY_LAYOUT, height=280)
    layout_ltv["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="Members")
    layout_ltv["margin"] = dict(l=0, r=0, t=30, b=0)
    fig_ltv.update_layout(**layout_ltv)
    st.plotly_chart(fig_ltv, use_container_width=True, config={"displayModeBar": False})

with col4:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Payment Method Breakdown</div>
        <div class="chart-subtitle">
            Active members · HK vs Indonesia payment preferences
        </div>
    </div>
    """, unsafe_allow_html=True)

    pm_data = (
        filtered_active.groupby(["payment_method", "market"])
        .size().reset_index(name="count")
    )
    pm_pivot = pm_data.pivot(index="payment_method", columns="market", values="count").fillna(0)

    fig_pm = go.Figure()
    for mkt, color in [("Hong Kong", COLORS["green"]), ("Indonesia", COLORS["blue"])]:
        if mkt in pm_pivot.columns:
            fig_pm.add_trace(go.Bar(
                name=mkt,
                x=pm_pivot.index,
                y=pm_pivot[mkt],
                marker_color=color,
                opacity=0.9,
                hovertemplate=f"<b>%{{x}}</b><br>{mkt}: %{{y:,}}<extra></extra>",
            ))

    layout_pm = dict(**PLOTLY_LAYOUT, height=280, barmode="group")
    layout_pm["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                                yanchor="bottom", y=1.02, xanchor="right", x=1)
    fig_pm.update_layout(**layout_pm)
    st.plotly_chart(fig_pm, use_container_width=True, config={"displayModeBar": False})

# ── Revenue trend ─────────────────────────────
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="chart-card">
    <div class="chart-title">Monthly Recurring Revenue Trend 2015–2024</div>
    <div class="chart-subtitle">
        Cumulative monthly revenue from active members by market · HK$ · Synthetic data
    </div>
</div>
""", unsafe_allow_html=True)

rev_by_month = (
    filtered_active
    .assign(month=filtered_active["join_date"].apply(lambda d: d.strftime("%Y-%m")))
    .groupby(["month", "market"])["monthly_amount"]
    .sum().reset_index()
)
rev_by_month = rev_by_month.sort_values("month")

fig_rev = go.Figure()
for mkt, color in [("Hong Kong", COLORS["green"]), ("Indonesia", COLORS["blue"])]:
    sub = rev_by_month[rev_by_month["market"] == mkt].copy()
    sub["cumulative"] = sub["monthly_amount"].cumsum()
    fig_rev.add_trace(go.Scatter(
        x=sub["month"], y=sub["cumulative"],
        mode="lines", name=mkt,
        line=dict(color=color, width=2.5),
        fill="tozeroy",
        fillcolor=f"rgba({','.join(str(int(color.lstrip('#')[i:i+2], 16)) for i in (0,2,4))},0.07)",
        hovertemplate=f"<b>{mkt}</b><br>%{{x}}<br>Cumulative MRR: HK$%{{y:,.0f}}<extra></extra>",
    ))

layout_rev = dict(**PLOTLY_LAYOUT, height=280)
layout_rev["xaxis"] = dict(**PLOTLY_LAYOUT["xaxis"],
                            tickangle=-30, nticks=20)
layout_rev["yaxis"] = dict(**PLOTLY_LAYOUT["yaxis"], title="Cumulative MRR (HK$)")
layout_rev["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                             yanchor="bottom", y=1.02, xanchor="right", x=1)
fig_rev.update_layout(**layout_rev)
st.plotly_chart(fig_rev, use_container_width=True, config={"displayModeBar": False})

st.markdown("""
<div class="insight-box">
    <strong>Portfolio insight:</strong> Hong Kong generates ~62% of revenue but Indonesia's
    member growth rate is ~1.4× higher, indicating strong expansion potential.
    Cross-market CRM data harmonisation — a key part of this role — is essential to
    track and compare these portfolios accurately.
</div>
""", unsafe_allow_html=True)
