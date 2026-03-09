import streamlit as st
from utils.styles import load_css, COLORS

st.set_page_config(
    page_title="About · Conservation Analytics",
    page_icon="👤", layout="wide", initial_sidebar_state="expanded"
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

# ── Header ────────────────────────────────────
st.markdown("""
<div class="section-header">
    <div class="section-tag">Chapter 5</div>
    <h2 class="section-title">About This Project</h2>
    <p class="section-desc">
        Why I built this, what it demonstrates, and who I am.
    </p>
</div>
<div class="hero-divider"></div>
""", unsafe_allow_html=True)

col_left, col_right = st.columns([3, 2], gap="large")

with col_left:
    # ── About the project ─────────────────────
    st.markdown("""
    <div class="chart-card" style="margin-bottom:1rem;">
        <div class="chart-title" style="font-size:1rem;margin-bottom:0.75rem;">
            🎯 Why I Built This
        </div>
        <p style="color:#9CA3AF;font-size:0.9rem;line-height:1.75;margin:0;">
            I applied for a <strong style="color:#E5E7EB">CRM & Data Analyst role at a
            conservation NGO in Hong Kong</strong> — and rather than just send a resume,
            I wanted to show exactly what I'd bring to the role.
        </p>
        <p style="color:#9CA3AF;font-size:0.9rem;line-height:1.75;margin-top:0.75rem;">
            This dashboard is purpose-built to mirror the role's core responsibilities:
            membership database management, fundraising analytics, data quality operations,
            and reporting for non-technical stakeholders — all in a conservation context.
        </p>
        <p style="color:#9CA3AF;font-size:0.9rem;line-height:1.75;margin-top:0.75rem;">
            The environmental data is real (sourced from Our World in Data, WWF, and
            Global Forest Watch). The CRM and campaign data is synthetic but modelled
            on realistic conservation NGO membership patterns.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ── Skills matrix ─────────────────────────
    st.markdown("""
    <div class="chart-card" style="margin-bottom:1rem;">
        <div class="chart-title" style="font-size:1rem;margin-bottom:1rem;">
            🛠️ Skills Demonstrated Here
        </div>
    """, unsafe_allow_html=True)

    skills = [
        ("CRM Data Management",        "Membership database modelling, data imports/exports, coding adjustments", "green"),
        ("SQL-style Analysis",          "Cohort queries, segmentation, lifetime value, retention calculations",     "blue"),
        ("Dashboard Design",            "Multi-page Streamlit app with Plotly — equivalent to PowerBI reporting",  "blue"),
        ("Data Quality & Integrity",    "Deduplication impact analysis, completeness metrics, exception handling",  "green"),
        ("Payment Reconciliation",      "Daily transaction matching, exception tracking, revenue reporting",        "amber"),
        ("Data Storytelling",           "Narrative arc connecting environmental data to CRM operations",            "green"),
        ("Python",                      "Pandas, NumPy, Plotly, Streamlit — all code available on GitHub",         "blue"),
        ("Process Automation",          "Data generation pipelines, caching, modular architecture",                "amber"),
    ]

    for skill, desc, color in skills:
        st.markdown(f"""
        <div style="display:flex;gap:0.75rem;align-items:flex-start;
                    border-bottom:1px solid #1E2A3B;padding:0.75rem 0;">
            <span class="tag {color}" style="flex-shrink:0;white-space:nowrap;">{skill}</span>
            <span style="font-size:0.82rem;color:#6B7280;line-height:1.5;">{desc}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

with col_right:
    # ── Profile card ──────────────────────────
    st.markdown("""
    <div class="chart-card" style="margin-bottom:1rem;">
        <div style="text-align:center;padding:1rem 0;">
            <div style="width:72px;height:72px;background:linear-gradient(135deg,#10B981,#3B82F6);
                        border-radius:50%;margin:0 auto 1rem;display:flex;align-items:center;
                        justify-content:center;font-size:2rem;">
                AC
            </div>
            <div style="font-size:1.2rem;font-weight:700;color:#F9FAFB;">Arnaud Chacon</div>
            <div style="font-size:0.85rem;color:#10B981;margin:0.25rem 0 0.75rem;">
                CRM & Data Analytics
            </div>
            <div style="font-size:0.8rem;color:#6B7280;line-height:1.6;">
                Data and CRM analyst with hands-on experience managing membership
                databases, building dashboards, ensuring data quality at scale,
                and automating reporting workflows in fintech and international environments.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Experience timeline ───────────────────
    st.markdown("""
    <div class="chart-card" style="margin-bottom:1rem;">
        <div class="chart-title" style="font-size:0.95rem;margin-bottom:1rem;">
            Experience
        </div>
    """, unsafe_allow_html=True)

    timeline = [
        ("2024–Present", "NATO Brussels", "Finance Operations & Data Analyst",
         "Oracle/SAP · 80–120 bank transactions/day · International compliance environment",
         COLORS["blue"]),
        ("2024",         "PayPlug (BPCE Group)", "CRM & Data Operations Analyst",
         "HubSpot + Salesforce · 100k+ record dedup · 10+ dashboards · VBA/Python automation",
         COLORS["green"]),
        ("2022–2023",    "Independent Consultant", "Data & Automation",
         "Dashboards, reporting pipelines, Python/SQL/Apps Script for international clients",
         COLORS["amber"]),
        ("2022",         "Cabinet ACH", "Junior Auditor",
         "Financial data reconciliation across 15+ corporate clients",
         COLORS["muted"]),
    ]

    for period, company, title, desc, color in timeline:
        st.markdown(f"""
        <div style="display:flex;gap:0.75rem;border-left:2px solid {color};
                    padding-left:0.75rem;margin-bottom:1rem;">
            <div>
                <div style="font-size:0.7rem;color:#6B7280;font-weight:600;
                            text-transform:uppercase;letter-spacing:0.06em;">{period}</div>
                <div style="font-size:0.9rem;font-weight:600;color:#E5E7EB;margin:0.15rem 0 0.1rem;">{company}</div>
                <div style="font-size:0.8rem;color:{color};margin-bottom:0.25rem;">{title}</div>
                <div style="font-size:0.78rem;color:#6B7280;line-height:1.5;">{desc}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # ── Tech stack ────────────────────────────
    st.markdown("""
    <div class="chart-card">
        <div class="chart-title" style="font-size:0.95rem;margin-bottom:0.75rem;">
            Key Skills
        </div>
        <div style="display:flex;flex-wrap:wrap;gap:0.35rem;">
            <span class="tag green">HubSpot / Salesforce</span>
            <span class="tag green">SQL</span>
            <span class="tag green">Python</span>
            <span class="tag blue">PowerBI</span>
            <span class="tag blue">Advanced Excel</span>
            <span class="tag blue">PowerQuery / VBA</span>
            <span class="tag amber">Oracle / SAP ERP</span>
            <span class="tag amber">Bank Reconciliation</span>
            <span class="tag">Data Quality</span>
            <span class="tag">SOP Documentation</span>
            <span class="tag">UAT Testing</span>
            <span class="tag">Agile / Jira</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Languages ──────────────────────────────────
st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="chart-card">
    <div class="chart-title" style="font-size:0.95rem;margin-bottom:0.75rem;">Languages</div>
    <div style="display:flex;gap:2rem;flex-wrap:wrap;">
        <div style="text-align:center;">
            <div style="font-size:1.4rem;">🇫🇷</div>
            <div style="font-size:0.82rem;color:#E5E7EB;font-weight:600;">French</div>
            <div style="font-size:0.72rem;color:#10B981;">Native</div>
        </div>
        <div style="text-align:center;">
            <div style="font-size:1.4rem;">🇬🇧</div>
            <div style="font-size:0.82rem;color:#E5E7EB;font-weight:600;">English</div>
            <div style="font-size:0.72rem;color:#10B981;">Native</div>
        </div>
        <div style="text-align:center;">
            <div style="font-size:1.4rem;">🇪🇸</div>
            <div style="font-size:0.82rem;color:#E5E7EB;font-weight:600;">Spanish</div>
            <div style="font-size:0.72rem;color:#F59E0B;">Intermediate</div>
        </div>
        <div style="text-align:center;">
            <div style="font-size:1.4rem;">🇰🇷</div>
            <div style="font-size:0.82rem;color:#E5E7EB;font-weight:600;">Korean</div>
            <div style="font-size:0.72rem;color:#6B7280;">Beginner</div>
        </div>
        <div style="text-align:center;">
            <div style="font-size:1.4rem;">🇨🇳</div>
            <div style="font-size:0.82rem;color:#E5E7EB;font-weight:600;">Mandarin</div>
            <div style="font-size:0.72rem;color:#6B7280;">Beginner</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Data sources ───────────────────────────────
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="chart-card">
    <div class="chart-title" style="font-size:0.9rem;margin-bottom:0.75rem;">Data Sources & Methodology</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;">
        <div>
            <div style="font-size:0.72rem;font-weight:700;text-transform:uppercase;
                        letter-spacing:0.08em;color:#10B981;margin-bottom:0.5rem;">Real Environmental Data</div>
            <ul style="font-size:0.8rem;color:#6B7280;line-height:1.8;padding-left:1.25rem;margin:0;">
                <li>CO₂ data: Our World in Data (OWID) GitHub</li>
                <li>Living Planet Index: WWF Living Planet Report 2022</li>
                <li>IUCN Red List: Summary Statistics 2023-1</li>
                <li>Forest loss: Global Forest Watch</li>
                <li>Ocean Health Index: OHI 2022</li>
            </ul>
        </div>
        <div>
            <div style="font-size:0.72rem;font-weight:700;text-transform:uppercase;
                        letter-spacing:0.08em;color:#F59E0B;margin-bottom:0.5rem;">Synthetic CRM Data</div>
            <ul style="font-size:0.8rem;color:#6B7280;line-height:1.8;padding-left:1.25rem;margin:0;">
                <li>8,500 member records — NumPy seeded generation</li>
                <li>Distributions based on published NGO benchmarks</li>
                <li>No real donor data used — fully anonymized</li>
                <li>Payment and campaign data: realistic simulations</li>
            </ul>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)
