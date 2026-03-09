import streamlit as st


def load_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ── Global ── */
    * { font-family: 'Inter', sans-serif !important; }

    .stApp {
        background: #0A0F1E;
    }

    #MainMenu, footer, header { visibility: hidden; }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: #0D1424 !important;
        border-right: 1px solid #1E2A3B;
    }
    [data-testid="stSidebar"] .block-container {
        padding-top: 2rem;
    }

    /* ── Main content ── */
    .block-container {
        padding: 2rem 3rem !important;
        max-width: 1400px;
    }

    /* ── Hero ── */
    .hero-section {
        position: relative;
        padding: 4rem 0 3rem 0;
        overflow: hidden;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.3);
        color: #10B981;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        padding: 0.35rem 1rem;
        border-radius: 999px;
        margin-bottom: 1.5rem;
    }
    .hero-title {
        font-size: clamp(2.5rem, 5vw, 4rem) !important;
        font-weight: 800 !important;
        line-height: 1.1 !important;
        color: #F9FAFB !important;
        margin: 0 0 1rem 0 !important;
        letter-spacing: -0.03em;
    }
    .hero-accent {
        background: linear-gradient(135deg, #10B981 0%, #3B82F6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .hero-subtitle {
        font-size: 1.15rem !important;
        color: #9CA3AF !important;
        max-width: 580px;
        line-height: 1.7;
        margin: 0 0 1.5rem 0 !important;
    }
    .hero-meta {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        color: #6B7280;
        font-size: 0.9rem;
        font-weight: 500;
    }
    .hero-meta .separator { color: #374151; }
    .hero-divider {
        height: 1px;
        background: linear-gradient(90deg, #10B981 0%, #3B82F6 40%, transparent 100%);
        opacity: 0.3;
        margin: 2rem 0;
    }

    /* ── Metric cards ── */
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin: 2rem 0;
    }
    .metric-card {
        background: #111827;
        border: 1px solid #1E2A3B;
        border-radius: 16px;
        padding: 1.5rem;
        transition: border-color 0.2s, transform 0.2s;
    }
    .metric-card:hover {
        border-color: #10B981;
        transform: translateY(-2px);
    }
    .metric-label {
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #6B7280;
        margin-bottom: 0.5rem;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #F9FAFB;
        line-height: 1;
        margin-bottom: 0.25rem;
    }
    .metric-delta {
        font-size: 0.8rem;
        font-weight: 500;
    }
    .metric-delta.positive { color: #10B981; }
    .metric-delta.negative { color: #EF4444; }
    .metric-delta.neutral  { color: #6B7280; }

    /* ── Section headers ── */
    .section-header {
        margin: 2.5rem 0 1.5rem 0;
    }
    .section-tag {
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: #10B981;
        margin-bottom: 0.4rem;
    }
    .section-title {
        font-size: 1.6rem !important;
        font-weight: 700 !important;
        color: #F9FAFB !important;
        letter-spacing: -0.02em;
        margin: 0 0 0.5rem 0 !important;
    }
    .section-desc {
        color: #6B7280;
        font-size: 0.95rem;
        max-width: 620px;
        line-height: 1.6;
    }

    /* ── Chart containers ── */
    .chart-card {
        background: #111827;
        border: 1px solid #1E2A3B;
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
    }
    .chart-title {
        font-size: 0.95rem;
        font-weight: 600;
        color: #E5E7EB;
        margin-bottom: 0.25rem;
    }
    .chart-subtitle {
        font-size: 0.8rem;
        color: #6B7280;
        margin-bottom: 1rem;
    }

    /* ── Insight callout ── */
    .insight-box {
        background: rgba(16, 185, 129, 0.07);
        border-left: 3px solid #10B981;
        border-radius: 0 8px 8px 0;
        padding: 1rem 1.25rem;
        margin: 1.25rem 0;
        font-size: 0.9rem;
        color: #D1FAE5;
        line-height: 1.6;
    }
    .insight-box strong { color: #10B981; }

    .warning-box {
        background: rgba(245, 158, 11, 0.07);
        border-left: 3px solid #F59E0B;
        border-radius: 0 8px 8px 0;
        padding: 1rem 1.25rem;
        margin: 1.25rem 0;
        font-size: 0.9rem;
        color: #FEF3C7;
        line-height: 1.6;
    }
    .warning-box strong { color: #F59E0B; }

    /* ── Nav cards (home page) ── */
    .nav-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1rem;
        margin-top: 1rem;
    }
    .nav-card {
        background: #111827;
        border: 1px solid #1E2A3B;
        border-radius: 16px;
        padding: 1.5rem;
        cursor: pointer;
        transition: all 0.2s;
        text-decoration: none;
    }
    .nav-card:hover {
        border-color: #10B981;
        background: #131F30;
    }
    .nav-card-icon {
        font-size: 1.75rem;
        margin-bottom: 0.75rem;
    }
    .nav-card-title {
        font-size: 1rem;
        font-weight: 600;
        color: #E5E7EB;
        margin-bottom: 0.35rem;
    }
    .nav-card-desc {
        font-size: 0.82rem;
        color: #6B7280;
        line-height: 1.5;
    }

    /* ── Table styling ── */
    .stDataFrame {
        border: 1px solid #1E2A3B !important;
        border-radius: 12px !important;
        overflow: hidden !important;
    }

    /* ── Sidebar nav labels ── */
    .sidebar-label {
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: #4B5563;
        padding: 1rem 1rem 0.4rem 1rem;
    }

    /* ── Tags ── */
    .tag {
        display: inline-block;
        background: #1F2937;
        border: 1px solid #374151;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 500;
        color: #9CA3AF;
        padding: 0.2rem 0.6rem;
        margin: 0.15rem;
    }
    .tag.green  { background: rgba(16,185,129,0.1); border-color: rgba(16,185,129,0.3); color: #10B981; }
    .tag.blue   { background: rgba(59,130,246,0.1); border-color: rgba(59,130,246,0.3); color: #3B82F6; }
    .tag.amber  { background: rgba(245,158,11,0.1); border-color: rgba(245,158,11,0.3); color: #F59E0B; }

    /* ── Plotly chart background fix ── */
    .js-plotly-plot .plotly .bg { fill: transparent !important; }

    /* ── Streamlit widget tweaks ── */
    .stSelectbox label, .stSlider label, .stRadio label {
        color: #9CA3AF !important;
        font-size: 0.85rem !important;
    }
    div[data-testid="stMetric"] {
        background: #111827;
        border: 1px solid #1E2A3B;
        border-radius: 12px;
        padding: 1rem 1.25rem;
    }
    div[data-testid="stMetric"] label {
        color: #6B7280 !important;
        font-size: 0.75rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.06em;
    }
    div[data-testid="stMetricValue"] {
        color: #F9FAFB !important;
        font-size: 1.75rem !important;
        font-weight: 700 !important;
    }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #0A0F1E; }
    ::-webkit-scrollbar-thumb { background: #1E2A3B; border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: #374151; }
    </style>
    """, unsafe_allow_html=True)


def metric_card(label: str, value: str, delta: str = "", delta_type: str = "neutral"):
    delta_html = f'<div class="metric-delta {delta_type}">{delta}</div>' if delta else ""
    return f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        {delta_html}
    </div>
    """


def section_header(tag: str, title: str, desc: str = ""):
    desc_html = f'<p class="section-desc">{desc}</p>' if desc else ""
    return f"""
    <div class="section-header">
        <div class="section-tag">{tag}</div>
        <h2 class="section-title">{title}</h2>
        {desc_html}
    </div>
    """


def chart_card(title: str, subtitle: str = ""):
    sub_html = f'<div class="chart-subtitle">{subtitle}</div>' if subtitle else ""
    return f"""
    <div class="chart-card">
        <div class="chart-title">{title}</div>
        {sub_html}
    """


def insight_box(text: str):
    return f'<div class="insight-box">{text}</div>'


def warning_box(text: str):
    return f'<div class="warning-box">{text}</div>'


PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#9CA3AF", size=12),
    margin=dict(l=0, r=0, t=30, b=0),
    xaxis=dict(
        gridcolor="#1E2A3B",
        linecolor="#1E2A3B",
        tickfont=dict(color="#6B7280", size=11),
        title_font=dict(color="#9CA3AF"),
        zeroline=False,
    ),
    yaxis=dict(
        gridcolor="#1E2A3B",
        linecolor="#1E2A3B",
        tickfont=dict(color="#6B7280", size=11),
        title_font=dict(color="#9CA3AF"),
        zeroline=False,
    ),
    legend=dict(
        bgcolor="rgba(0,0,0,0)",
        bordercolor="#1E2A3B",
        font=dict(color="#9CA3AF", size=11),
    ),
    colorway=["#10B981", "#3B82F6", "#F59E0B", "#8B5CF6", "#EF4444", "#06B6D4"],
)

COLORS = {
    "green":  "#10B981",
    "blue":   "#3B82F6",
    "amber":  "#F59E0B",
    "purple": "#8B5CF6",
    "red":    "#EF4444",
    "cyan":   "#06B6D4",
    "muted":  "#6B7280",
    "surface": "#111827",
    "border": "#1E2A3B",
}
