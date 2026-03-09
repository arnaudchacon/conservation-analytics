import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np

from utils.styles import load_css, PLOTLY_LAYOUT, COLORS
from utils.data_generator import generate_payment_data, generate_data_quality_report

st.set_page_config(
    page_title="Data Operations · Conservation Analytics",
    page_icon="⚙️", layout="wide", initial_sidebar_state="expanded"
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
        All operational data is <strong style="color:#6B7280">synthetic & anonymized</strong>
    </div>
    """, unsafe_allow_html=True)

# ── Header ────────────────────────────────────
st.markdown("""
<div class="section-header">
    <div class="section-tag">Chapter 4 · Synthetic Data</div>
    <h2 class="section-title">Data Operations</h2>
    <p class="section-desc">
        The operational engine behind a membership database — data quality management,
        deduplication impact, daily payment reconciliations, and ETL monitoring.
        The unglamorous work that makes everything else reliable.
    </p>
</div>
<div class="hero-divider"></div>
""", unsafe_allow_html=True)

# ── Data quality section ───────────────────────
st.markdown("""
<div class="section-header">
    <div class="section-tag">Data Quality</div>
    <h2 class="section-title" style="font-size:1.2rem !important;">
        CRM Deduplication Project — Before & After
    </h2>
</div>
""", unsafe_allow_html=True)

dq = generate_data_quality_report()
before = dq["before"]
after  = dq["after"]

col_b, col_a = st.columns(2, gap="medium")

def dq_card(label, before_val, after_val, fmt="{:,}", is_good_when_lower=True):
    b = fmt.format(before_val) if isinstance(before_val, (int, float)) else before_val
    a = fmt.format(after_val)  if isinstance(after_val, (int, float)) else after_val
    if is_good_when_lower:
        delta_val = after_val - before_val
        color = COLORS["green"] if delta_val <= 0 else COLORS["red"]
        delta_str = f"{delta_val:+,}" if isinstance(delta_val, int) else f"{delta_val:+.1f}"
    else:
        delta_val = after_val - before_val
        color = COLORS["green"] if delta_val >= 0 else COLORS["red"]
        delta_str = f"{delta_val:+,}" if isinstance(delta_val, int) else f"{delta_val:+.1f}"
    return f"""
    <div class="metric-card" style="margin-bottom:0.75rem;">
        <div class="metric-label">{label}</div>
        <div style="display:flex; align-items:baseline; gap:1.5rem; margin-top:0.5rem;">
            <div>
                <div style="font-size:0.65rem;color:#6B7280;margin-bottom:2px;">BEFORE</div>
                <div style="font-size:1.3rem;font-weight:700;color:#EF4444;">{b}</div>
            </div>
            <div style="color:#374151;font-size:1.2rem;">→</div>
            <div>
                <div style="font-size:0.65rem;color:#6B7280;margin-bottom:2px;">AFTER</div>
                <div style="font-size:1.3rem;font-weight:700;color:#10B981;">{a}</div>
            </div>
            <div style="margin-left:auto;font-size:0.85rem;font-weight:600;color:{color};">
                {delta_str}
            </div>
        </div>
    </div>
    """

with col_b:
    st.markdown("""
    <div style="font-size:0.72rem;font-weight:700;text-transform:uppercase;
                letter-spacing:0.08em;color:#EF4444;margin-bottom:0.75rem;">
        Issues Resolved
    </div>
    """, unsafe_allow_html=True)
    st.markdown(dq_card("Duplicate Records",      before["duplicates"],   after["duplicates"]), unsafe_allow_html=True)
    st.markdown(dq_card("Missing Email",          before["missing_email"], after["missing_email"]), unsafe_allow_html=True)
    st.markdown(dq_card("Invalid Phone",          before["invalid_phone"], after["invalid_phone"]), unsafe_allow_html=True)
    st.markdown(dq_card("Currency Mismatches",    before["wrong_currency"], after["wrong_currency"]), unsafe_allow_html=True)
    st.markdown(dq_card("Unmatched Payments",     before["unmatched_payments"], after["unmatched_payments"]), unsafe_allow_html=True)

with col_a:
    st.markdown("""
    <div style="font-size:0.72rem;font-weight:700;text-transform:uppercase;
                letter-spacing:0.08em;color:#10B981;margin-bottom:0.75rem;">
        Database Health
    </div>
    """, unsafe_allow_html=True)
    st.markdown(dq_card("Total Records",     before["total_records"], after["total_records"]), unsafe_allow_html=True)
    st.markdown(
        dq_card("Data Completeness %", before["completeness_pct"], after["completeness_pct"],
                fmt="{:.1f}%", is_good_when_lower=False),
        unsafe_allow_html=True
    )

    # Visual completeness gauge
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=after["completeness_pct"],
        delta=dict(reference=before["completeness_pct"],
                   increasing=dict(color=COLORS["green"]),
                   decreasing=dict(color=COLORS["red"]),
                   font=dict(size=14)),
        title=dict(text="Data Completeness", font=dict(color="#9CA3AF", size=13)),
        number=dict(suffix="%", font=dict(color="#F9FAFB", size=28)),
        gauge=dict(
            axis=dict(range=[0, 100], tickfont=dict(color="#6B7280", size=10)),
            bar=dict(color=COLORS["green"]),
            bgcolor="#111827",
            bordercolor="#1E2A3B",
            steps=[
                dict(range=[0, 60],  color="#1A0A0A"),
                dict(range=[60, 80], color="#1C1500"),
                dict(range=[80, 100],color="#0A1F14"),
            ],
            threshold=dict(line=dict(color=COLORS["amber"], width=3), thickness=0.8, value=95),
        ),
    ))
    layout_gauge = dict(
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#9CA3AF"),
        height=220,
        margin=dict(l=20, r=20, t=30, b=0),
    )
    fig_gauge.update_layout(**layout_gauge)
    st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})

st.markdown("""
<div class="insight-box">
    <strong>Project context:</strong> This mirrors the 100k+ record deduplication I led at PayPlug,
    where restoring data integrity directly unblocked revenue reporting and cross-team reconciliation.
    The same work in a conservation NGO CRM ensures donor relationships are accurately tracked
    and no supporters fall through the cracks.
</div>
""", unsafe_allow_html=True)

# ── Payment reconciliation section ────────────
st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="section-header">
    <div class="section-tag">Payment Ops</div>
    <h2 class="section-title" style="font-size:1.2rem !important;">
        Daily Payment Reconciliation — 2024
    </h2>
</div>
""", unsafe_allow_html=True)

pay = generate_payment_data()

pk1, pk2, pk3, pk4 = st.columns(4)
with pk1: st.metric("Total Transactions 2024", f"{pay['transactions'].sum():,}")
with pk2: st.metric("Total Revenue",           f"HK${pay['revenue_hkd'].sum()/1e6:.1f}M")
with pk3: st.metric("Avg Match Rate",          f"{pay['match_rate'].mean()*100:.2f}%")
with pk4: st.metric("Total Exceptions",        f"{pay['exceptions'].sum():,}")

st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

col5, col6 = st.columns([3, 2], gap="medium")

with col5:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Daily Transaction Volume & Match Rate — 2024</div>
        <div class="chart-subtitle">Business days · dual axis · Synthetic data</div>
    </div>
    """, unsafe_allow_html=True)

    # Sample to weekly for readability
    pay_weekly = pay.set_index("date").resample("W").agg({
        "transactions": "sum", "match_rate": "mean",
        "revenue_hkd": "sum", "exceptions": "sum"
    }).reset_index()

    fig_pay = go.Figure()
    fig_pay.add_trace(go.Bar(
        x=pay_weekly["date"], y=pay_weekly["transactions"],
        name="Transactions", marker_color=COLORS["blue"], opacity=0.7,
        hovertemplate="<b>Week of %{x|%d %b}</b><br>Transactions: %{y:,}<extra></extra>",
        yaxis="y1",
    ))
    fig_pay.add_trace(go.Scatter(
        x=pay_weekly["date"], y=pay_weekly["match_rate"] * 100,
        name="Match Rate %", mode="lines",
        line=dict(color=COLORS["green"], width=2.5),
        hovertemplate="<b>Week of %{x|%d %b}</b><br>Match Rate: %{y:.2f}%<extra></extra>",
        yaxis="y2",
    ))

    layout_pay = dict(**PLOTLY_LAYOUT, height=280)
    layout_pay["yaxis"]  = dict(**PLOTLY_LAYOUT["yaxis"], title="Transactions")
    layout_pay["yaxis2"] = dict(
        title="Match Rate (%)", overlaying="y", side="right",
        tickfont=dict(color="#6B7280", size=11),
        title_font=dict(color="#9CA3AF"),
        range=[95, 100.5],
        gridcolor="rgba(0,0,0,0)", zeroline=False,
    )
    layout_pay["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                                 yanchor="bottom", y=1.02, xanchor="right", x=1)
    fig_pay.update_layout(**layout_pay)
    st.plotly_chart(fig_pay, use_container_width=True, config={"displayModeBar": False})

with col6:
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title">Monthly Exceptions by Type</div>
        <div class="chart-subtitle">Reconciliation issues requiring investigation · 2024</div>
    </div>
    """, unsafe_allow_html=True)

    monthly_stats = pay.groupby("month").agg(
        exceptions=("exceptions", "sum"),
        reversals=("reversals", "sum"),
    ).reset_index()
    month_names = ["Jan","Feb","Mar","Apr","May","Jun",
                   "Jul","Aug","Sep","Oct","Nov","Dec"]
    monthly_stats["month_name"] = monthly_stats["month"].apply(lambda m: month_names[m-1])

    fig_exc = go.Figure()
    for col_name, label, color in [
        ("exceptions", "Exceptions", COLORS["amber"]),
        ("reversals",  "Reversals",  COLORS["red"]),
    ]:
        fig_exc.add_trace(go.Bar(
            x=monthly_stats["month_name"], y=monthly_stats[col_name],
            name=label, marker_color=color, opacity=0.85,
            hovertemplate=f"<b>%{{x}}</b><br>{label}: %{{y:,}}<extra></extra>",
        ))

    layout_exc = dict(**PLOTLY_LAYOUT, height=280, barmode="stack")
    layout_exc["legend"] = dict(**PLOTLY_LAYOUT["legend"], orientation="h",
                                 yanchor="bottom", y=1.02, xanchor="right", x=1)
    fig_exc.update_layout(**layout_exc)
    st.plotly_chart(fig_exc, use_container_width=True, config={"displayModeBar": False})

# ── ETL / Process workflow visual ─────────────
st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="section-header">
    <div class="section-tag">Workflow</div>
    <h2 class="section-title" style="font-size:1.2rem !important;">
        Data Pipeline Architecture
    </h2>
    <p class="section-desc">
        Simplified view of the CRM data flow — from source systems through transformation
        to reporting outputs.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="chart-card">
<div style="padding: 1.5rem 0; overflow-x: auto;">
<div style="display:flex; align-items:center; justify-content:space-between;
            gap:0.5rem; min-width:700px;">

    <!-- Sources -->
    <div style="display:flex;flex-direction:column;gap:0.75rem;flex:0 0 auto;width:130px;">
        <div style="background:#1A2A1A;border:1px solid #10B981;border-radius:10px;
                    padding:0.6rem 0.75rem;font-size:0.78rem;color:#10B981;text-align:center;">
            🏦 Bank Files<br><span style="color:#6B7280;font-size:0.68rem">Daily CSV</span>
        </div>
        <div style="background:#1A2A1A;border:1px solid #10B981;border-radius:10px;
                    padding:0.6rem 0.75rem;font-size:0.78rem;color:#10B981;text-align:center;">
            🌐 Online Forms<br><span style="color:#6B7280;font-size:0.68rem">API / Webhook</span>
        </div>
        <div style="background:#1A2A1A;border:1px solid #10B981;border-radius:10px;
                    padding:0.6rem 0.75rem;font-size:0.78rem;color:#10B981;text-align:center;">
            📞 Telemarketing<br><span style="color:#6B7280;font-size:0.68rem">Batch Import</span>
        </div>
    </div>

    <!-- Arrow -->
    <div style="color:#374151;font-size:1.5rem;flex:0 0 auto;">→</div>

    <!-- ETL -->
    <div style="background:#111827;border:1px solid #3B82F6;border-radius:12px;
                padding:1rem;flex:0 0 auto;width:140px;text-align:center;">
        <div style="font-size:0.8rem;font-weight:600;color:#3B82F6;margin-bottom:0.4rem;">
            ⚙️ ETL Layer
        </div>
        <div style="font-size:0.7rem;color:#6B7280;line-height:1.5;">
            Validation<br>Deduplication<br>Coding<br>Enrichment
        </div>
    </div>

    <!-- Arrow -->
    <div style="color:#374151;font-size:1.5rem;flex:0 0 auto;">→</div>

    <!-- CRM -->
    <div style="background:#111827;border:2px solid #10B981;border-radius:12px;
                padding:1rem;flex:0 0 auto;width:140px;text-align:center;">
        <div style="font-size:0.8rem;font-weight:600;color:#10B981;margin-bottom:0.4rem;">
            🗄️ CRM Database
        </div>
        <div style="font-size:0.7rem;color:#6B7280;line-height:1.5;">
            Salesforce /<br>Custom DB<br>SQL Server
        </div>
    </div>

    <!-- Arrow -->
    <div style="color:#374151;font-size:1.5rem;flex:0 0 auto;">→</div>

    <!-- Outputs -->
    <div style="display:flex;flex-direction:column;gap:0.75rem;flex:0 0 auto;width:140px;">
        <div style="background:#1A1A2A;border:1px solid #8B5CF6;border-radius:10px;
                    padding:0.6rem 0.75rem;font-size:0.78rem;color:#8B5CF6;text-align:center;">
            📊 PowerBI Dashboards
        </div>
        <div style="background:#1A1A2A;border:1px solid #8B5CF6;border-radius:10px;
                    padding:0.6rem 0.75rem;font-size:0.78rem;color:#8B5CF6;text-align:center;">
            📋 Weekly Reports
        </div>
        <div style="background:#1A1A2A;border:1px solid #8B5CF6;border-radius:10px;
                    padding:0.6rem 0.75rem;font-size:0.78rem;color:#8B5CF6;text-align:center;">
            📧 Marketing Lists
        </div>
    </div>

</div>
</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="insight-box">
    <strong>This is the operational layer</strong> that makes the membership and campaign analytics
    in the previous sections possible. At both PayPlug (HubSpot/Salesforce) and NATO (Oracle/SAP),
    I've lived in this pipeline — processing 80–120 transactions/day, maintaining integrity
    across currencies and systems, and building the reports that feed strategic decisions.
</div>
""", unsafe_allow_html=True)
