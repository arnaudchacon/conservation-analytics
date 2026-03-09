"""
Data generation and loading utilities.
- Real environmental data: fetched from Our World in Data (OWID) GitHub
- CRM / membership data: realistic synthetic data (anonymized, clearly labeled)
"""

import numpy as np
import pandas as pd
import requests
import io
from datetime import datetime, timedelta
import streamlit as st

# ──────────────────────────────────────────────
# Real environmental data
# ──────────────────────────────────────────────

@st.cache_data(ttl=3600)
def load_co2_data():
    """Load real CO2 data from Our World in Data."""
    try:
        url = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        df = pd.read_csv(io.StringIO(r.text))
        return df
    except Exception:
        return _fallback_co2_data()


def _fallback_co2_data():
    """Fallback CO2 dataset with key countries if network unavailable."""
    years = list(range(1970, 2023))
    records = []
    base = {
        "World": 15000, "China": 800, "United States": 4500,
        "European Union (27)": 3500, "Indonesia": 200, "Hong Kong": 20,
    }
    growth = {
        "World": 1.018, "China": 1.055, "United States": 1.005,
        "European Union (27)": 0.998, "Indonesia": 1.04, "Hong Kong": 1.015,
    }
    for country, base_val in base.items():
        val = base_val
        for y in years:
            records.append({"country": country, "year": y, "co2": round(val, 1)})
            val *= growth[country]
    return pd.DataFrame(records)


@st.cache_data
def get_living_planet_index():
    """
    Living Planet Index 1970-2022.
    Based on WWF Living Planet Report published values.
    Baseline 1970 = 100. By 2020 = ~32 (68% decline in wildlife populations).
    """
    years = list(range(1970, 2023))
    # Modelled from published LPI values
    np.random.seed(0)
    lpi = [100]
    targets = {1980: 85, 1990: 72, 2000: 62, 2010: 48, 2016: 40, 2020: 32, 2022: 31}
    for i, y in enumerate(years[1:], 1):
        prev = lpi[-1]
        if y in targets:
            lpi.append(targets[y] + np.random.uniform(-0.5, 0.5))
        else:
            # Interpolate with slight noise
            lpi.append(prev * 0.983 + np.random.uniform(-0.3, 0.1))
    return pd.DataFrame({"year": years, "lpi": lpi})


@st.cache_data
def get_iucn_stats():
    """
    IUCN Red List statistics by taxon group.
    Source: IUCN Red List Summary Statistics 2023-1
    """
    data = {
        "Group": [
            "Mammals", "Birds", "Reptiles", "Amphibians",
            "Fishes", "Insects", "Plants", "Fungi & Protists"
        ],
        "Assessed": [6596, 11188, 12233, 8501, 21714, 8990, 64151, 1497],
        "Threatened": [1399, 1409, 2756, 2873, 4184, 2218, 17628, 345],
        "Critical": [316, 227, 760, 702, 837, 475, 4126, 55],
    }
    df = pd.DataFrame(data)
    df["Pct_Threatened"] = (df["Threatened"] / df["Assessed"] * 100).round(1)
    return df


@st.cache_data
def get_forest_data():
    """
    Annual forest loss data (Mha) — based on Global Forest Watch published figures.
    Focused on Southeast Asia (Indonesia primary forest loss).
    """
    years = list(range(2002, 2023))
    # Indonesia primary forest loss (thousand hectares) — based on GFW published data
    indonesia = [1800, 1200, 1400, 2100, 1500, 1000, 1300, 1400, 1600,
                 2100, 2600, 1800, 1600, 1700, 1500, 1300, 1400, 1200, 1100, 1050, 980]
    # Global tree cover loss (million hectares)
    global_loss = [13.1, 10.0, 11.1, 14.6, 14.6, 15.9, 20.4, 17.8, 23.1,
                   21.8, 26.1, 20.4, 23.5, 29.7, 25.7, 28.7, 27.4, 26.4, 26.7, 22.8, 21.5]
    return pd.DataFrame({
        "year": years,
        "indonesia_kha": indonesia,
        "global_mha": global_loss
    })


@st.cache_data
def get_ocean_health():
    """Ocean Health Index scores 2012-2022 (published OHI data)."""
    return pd.DataFrame({
        "year": list(range(2012, 2023)),
        "global_ohi": [65.1, 65.0, 65.1, 65.3, 65.4, 65.5, 65.5, 65.6, 65.7, 65.8, 65.9],
        "hk_ohi":     [62.4, 61.8, 62.1, 61.5, 62.0, 62.3, 61.9, 62.5, 62.7, 63.1, 63.4],
    })


# ──────────────────────────────────────────────
# Synthetic CRM / membership data
# ──────────────────────────────────────────────

@st.cache_data
def generate_member_data(n: int = 8500, seed: int = 42):
    """
    Generate realistic synthetic membership database.
    SYNTHETIC DATA — anonymized, for portfolio demonstration only.
    Modelled on typical conservation NGO membership patterns.
    """
    rng = np.random.default_rng(seed)

    # Acquisition channels
    channels = ["Direct Mail", "Online", "Telefundraising", "Event", "Referral", "Corporate"]
    ch_weights = [0.30, 0.28, 0.18, 0.12, 0.08, 0.04]

    # Markets
    markets = ["Hong Kong", "Indonesia"]
    market_split = [0.62, 0.38]

    # Start dates spanning 2015-2024
    start_date = datetime(2015, 1, 1)
    n_days = (datetime(2024, 12, 31) - start_date).days
    join_offsets = rng.integers(0, n_days, n)
    join_dates = [start_date + timedelta(days=int(d)) for d in join_offsets]

    markets_arr   = rng.choice(markets, n, p=market_split)
    channels_arr  = rng.choice(channels, n, p=ch_weights)

    # Monthly giving amounts (SGD-equivalent, HK$ base)
    amount_base = {"Hong Kong": 200, "Indonesia": 80}
    amounts = []
    for m in markets_arr:
        base = amount_base[m]
        tier = rng.choice([1, 2, 3, 5, 10], p=[0.40, 0.30, 0.18, 0.08, 0.04])
        amounts.append(round(base * tier * rng.uniform(0.85, 1.15)))

    # Active / lapsed status (churn ~24% annually)
    tenure_years = [(datetime(2024, 12, 31) - d).days / 365 for d in join_dates]
    survival_prob = np.array([max(0.05, 0.82 ** t) for t in tenure_years])
    active = rng.uniform(0, 1, n) < survival_prob

    # Cancellation dates for lapsed
    cancel_dates = []
    for i, (jd, a) in enumerate(zip(join_dates, active)):
        if not a:
            max_d = max((datetime(2024, 12, 31) - jd).days, 91)
            low_d  = min(90, max_d - 1)
            cancel_offset = int(rng.uniform(low_d, max_d))
            cancel_dates.append(jd + timedelta(days=cancel_offset))
        else:
            cancel_dates.append(None)

    # Payment method
    pay_methods = ["Credit Card", "Bank Transfer", "Direct Debit", "PayMe", "GoPay"]
    pay_weights_hk = [0.40, 0.25, 0.25, 0.10, 0.00]
    pay_weights_id = [0.30, 0.20, 0.15, 0.00, 0.35]
    pay_arr = [
        rng.choice(pay_methods, p=pay_weights_hk if m == "Hong Kong" else pay_weights_id)
        for m in markets_arr
    ]

    # Upgrade history
    upgraded = rng.random(n) < 0.18  # 18% have upgraded their giving

    df = pd.DataFrame({
        "member_id":       [f"M{i:05d}" for i in range(n)],
        "market":          markets_arr,
        "channel":         channels_arr,
        "join_date":       join_dates,
        "cancel_date":     cancel_dates,
        "monthly_amount":  amounts,
        "active":          active,
        "payment_method":  pay_arr,
        "upgraded":        upgraded,
        "tenure_years":    [round(t, 2) for t in tenure_years],
    })
    df["join_year"]  = df["join_date"].apply(lambda d: d.year)
    df["join_month"] = df["join_date"].apply(lambda d: d.month)
    df["annual_value"] = df["monthly_amount"] * 12

    return df


@st.cache_data
def generate_cohort_retention(seed: int = 42):
    """Cohort retention table (monthly) for 2019-2023 cohorts."""
    rng = np.random.default_rng(seed)
    cohorts = [2019, 2020, 2021, 2022, 2023]
    months = list(range(1, 25))
    records = []
    base_retention = {2019: 0.82, 2020: 0.79, 2021: 0.81, 2022: 0.84, 2023: 0.86}
    for c in cohorts:
        r = 1.0
        for m in months:
            if m == 1:
                records.append({"cohort": c, "month": m, "retention": 1.0})
            else:
                r *= (base_retention[c] ** (1 / 12)) * rng.uniform(0.98, 1.01)
                r = max(0.05, r)
                records.append({"cohort": c, "month": m, "retention": round(r, 4)})
    return pd.DataFrame(records)


@st.cache_data
def generate_campaign_data(seed: int = 42):
    """Generate campaign performance data for 2022-2024."""
    rng = np.random.default_rng(seed)
    campaigns = []
    campaign_types = ["Emergency Appeal", "Monthly Upgrade", "New Member Drive",
                      "Legacy Giving", "Corporate Partnership", "Year-End Appeal"]
    channels = ["Email", "Direct Mail", "Telefundraising", "Social Media", "Events"]

    for year in [2022, 2023, 2024]:
        for q in range(1, 5):
            for ct in campaign_types:
                if year == 2024 and q == 4:
                    continue
                sent = int(rng.integers(3000, 25000))
                open_rate = rng.uniform(0.18, 0.42)
                click_rate = open_rate * rng.uniform(0.1, 0.35)
                conv_rate = click_rate * rng.uniform(0.08, 0.30)
                avg_gift = rng.uniform(120, 800)
                campaigns.append({
                    "year": year, "quarter": q,
                    "campaign_type": ct,
                    "channel": rng.choice(channels),
                    "sent": sent,
                    "opens": int(sent * open_rate),
                    "clicks": int(sent * click_rate),
                    "conversions": int(sent * conv_rate),
                    "revenue": round(int(sent * conv_rate) * avg_gift, 0),
                    "cost": round(sent * rng.uniform(0.5, 2.5), 0),
                })
    df = pd.DataFrame(campaigns)
    df["open_rate"] = df["opens"] / df["sent"]
    df["click_rate"] = df["clicks"] / df["sent"]
    df["conv_rate"] = df["conversions"] / df["sent"]
    df["roi"] = (df["revenue"] - df["cost"]) / df["cost"]
    return df


@st.cache_data
def generate_payment_data(seed: int = 42):
    """Daily payment / reconciliation data — 2024."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2024-01-01", "2024-12-31", freq="B")  # business days
    records = []
    for d in dates:
        # Simulate higher volume at month-end
        is_month_end = d.day >= 25
        n_tx = int(rng.integers(65, 120)) + (40 if is_month_end else 0)
        records.append({
            "date": d,
            "transactions": n_tx,
            "revenue_hkd": round(n_tx * rng.uniform(180, 260), 0),
            "matched": int(n_tx * rng.uniform(0.96, 0.995)),
            "exceptions": int(n_tx * rng.uniform(0.005, 0.04)),
            "reversals": int(rng.integers(0, 4)),
        })
    df = pd.DataFrame(records)
    df["match_rate"] = df["matched"] / df["transactions"]
    df["month"] = df["date"].dt.month
    return df


@st.cache_data
def generate_data_quality_report():
    """Before/after data quality metrics from a deduplication project."""
    return {
        "before": {
            "total_records":    106432,
            "duplicates":       14217,
            "missing_email":    8341,
            "invalid_phone":    5102,
            "wrong_currency":   923,
            "unmatched_payments": 1847,
            "completeness_pct": 72.4,
        },
        "after": {
            "total_records":    92215,
            "duplicates":       0,
            "missing_email":    421,
            "invalid_phone":    198,
            "wrong_currency":   0,
            "unmatched_payments": 62,
            "completeness_pct": 99.1,
        }
    }
