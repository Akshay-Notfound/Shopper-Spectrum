import difflib
import json
import os

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Shopper Spectrum | Retail Intelligence",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Adaptive Theme-Friendly CSS (works cleanly in both Dark and Light modes)
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }

    .block-container {
        padding-top: 1.6rem;
        padding-bottom: 2.5rem;
        max-width: 1280px;
    }

    /* Keyframe Animations */
    @keyframes fadeSlideUp {
        0% {
            opacity: 0;
            transform: translateY(14px);
        }
        100% {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes heroGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    @keyframes pulseDot {
        0%, 100% {
            transform: scale(1);
            opacity: 1;
            box-shadow: 0 0 0 0 rgba(52, 211, 153, 0.55);
        }
        50% {
            transform: scale(1.18);
            opacity: 0.85;
            box-shadow: 0 0 0 6px rgba(52, 211, 153, 0);
        }
    }

    @keyframes barGrow {
        from { transform: scaleX(0); }
        to { transform: scaleX(1); }
    }

    /* Global Smooth Transitions */
    div.stButton > button {
        transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1),
                    box-shadow 0.22s ease,
                    border-color 0.22s ease,
                    background-color 0.22s ease !important;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 18px rgba(99, 102, 241, 0.22);
    }
    div.stButton > button:active {
        transform: translateY(0) scale(0.98);
    }
    button[data-baseweb="tab"] {
        transition: color 0.2s ease, background-color 0.2s ease, transform 0.18s ease !important;
    }
    button[data-baseweb="tab"]:hover {
        transform: translateY(-1px);
    }

    /* Hero Banner */
    .hero-banner {
        background: linear-gradient(125deg, rgba(99, 102, 241, 0.18), rgba(16, 185, 129, 0.13), rgba(59, 130, 246, 0.16));
        background-size: 200% 200%;
        animation: heroGradient 12s ease infinite, fadeSlideUp 0.5s cubic-bezier(0.22, 1, 0.36, 1) both;
        border: 1px solid rgba(148, 163, 184, 0.28);
        border-radius: 16px;
        padding: 1.5rem 1.8rem;
        margin-bottom: 1.35rem;
        box-shadow: 0 8px 28px rgba(15, 23, 42, 0.12);
    }
    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        padding: 0.28rem 0.75rem;
        border-radius: 999px;
        background: rgba(99, 102, 241, 0.20);
        color: #818CF8;
        border: 1px solid rgba(129, 140, 248, 0.38);
        margin-bottom: 0.65rem;
    }
    .live-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #34D399;
        animation: pulseDot 2.2s ease-in-out infinite;
    }
    .hero-title {
        font-size: 2.05rem;
        font-weight: 800;
        color: inherit;
        margin: 0 0 0.3rem 0;
        line-height: 1.2;
    }
    .hero-subtitle {
        font-size: 0.98rem;
        color: inherit;
        opacity: 0.8;
        margin: 0;
    }

    /* Tech Stack Badges */
    .tech-strip {
        display: flex;
        flex-wrap: wrap;
        gap: 0.48rem;
        margin-top: 0.95rem;
    }
    .tech-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        font-size: 0.76rem;
        font-weight: 600;
        padding: 0.28rem 0.72rem;
        border-radius: 999px;
        background: rgba(15, 23, 42, 0.22);
        border: 1px solid rgba(148, 163, 184, 0.28);
        color: inherit;
        transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.2s ease, background 0.2s ease;
    }
    .tech-badge:hover {
        transform: translateY(-2px);
        border-color: var(--badge-color, #818CF8);
        background: rgba(99, 102, 241, 0.16);
    }
    .tech-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: var(--badge-color, #818CF8);
        display: inline-block;
    }

    /* Glassmorphic KPI Cards */
    .kpi-card {
        background: rgba(148, 163, 184, 0.08);
        border: 1px solid rgba(148, 163, 184, 0.22);
        border-top: 3px solid var(--accent, #6366F1);
        border-radius: 14px;
        padding: 1.05rem 1.2rem;
        animation: fadeSlideUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) var(--delay, 0s) both;
        transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.24s ease, box-shadow 0.24s ease;
    }
    .kpi-card:hover {
        transform: translateY(-4px);
        border-color: var(--accent, #6366F1);
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.16);
    }
    .kpi-label {
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        opacity: 0.72;
        color: inherit;
    }
    .kpi-value {
        font-size: 1.7rem;
        font-weight: 800;
        color: inherit;
        margin: 0.25rem 0 0.15rem 0;
    }
    .kpi-sub {
        font-size: 0.8rem;
        opacity: 0.68;
        color: inherit;
    }

    /* Segment Playbook Cards */
    .seg-card {
        background: rgba(148, 163, 184, 0.07);
        border: 1px solid rgba(148, 163, 184, 0.22);
        border-left: 5px solid var(--seg-color, #6366F1);
        border-radius: 12px;
        padding: 1rem 1.15rem;
        height: 100%;
        animation: fadeSlideUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) var(--delay, 0.08s) both;
        transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.24s ease, box-shadow 0.24s ease;
    }
    .seg-card:hover {
        transform: translateY(-4px);
        border-color: var(--seg-color, #6366F1);
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.16);
    }
    .seg-pill {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        padding: 0.18rem 0.55rem;
        border-radius: 999px;
        margin-bottom: 0.45rem;
    }
    .seg-name {
        font-size: 1.15rem;
        font-weight: 800;
        color: inherit;
        margin-bottom: 0.25rem;
    }
    .seg-metrics {
        font-size: 0.84rem;
        opacity: 0.82;
        margin-bottom: 0.45rem;
        color: inherit;
    }
    .seg-desc {
        font-size: 0.82rem;
        opacity: 0.72;
        line-height: 1.45;
        color: inherit;
    }

    /* Prediction Result Card */
    .result-card {
        background: rgba(148, 163, 184, 0.09);
        border: 1px solid rgba(148, 163, 184, 0.26);
        border-left: 6px solid var(--seg-color, #6366F1);
        border-radius: 14px;
        padding: 1.25rem 1.4rem;
        margin-top: 0.85rem;
        animation: fadeSlideUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) both;
        transition: transform 0.22s ease, box-shadow 0.22s ease;
    }
    .result-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.16);
    }
    .result-kicker {
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        margin-bottom: 0.25rem;
    }
    .result-title {
        font-size: 1.65rem;
        font-weight: 800;
        color: inherit;
        margin-bottom: 0.4rem;
    }
    .result-body {
        font-size: 0.92rem;
        opacity: 0.84;
        line-height: 1.5;
        color: inherit;
    }

    /* Recommendation Cards */
    .rec-card {
        background: rgba(148, 163, 184, 0.07);
        border: 1px solid rgba(148, 163, 184, 0.22);
        border-radius: 14px;
        padding: 0.95rem 1.15rem;
        margin-bottom: 0.75rem;
        animation: fadeSlideUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) var(--delay, 0s) both;
        transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.22s ease, box-shadow 0.22s ease;
    }
    .rec-card:hover {
        transform: translateX(5px);
        border-color: rgba(129, 140, 248, 0.65);
        box-shadow: 0 8px 20px rgba(99, 102, 241, 0.14);
    }
    .rec-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.35rem;
    }
    .rec-rank {
        font-size: 0.75rem;
        font-weight: 800;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        color: #818CF8;
    }
    .rec-badge {
        font-size: 0.72rem;
        font-weight: 700;
        padding: 0.16rem 0.55rem;
        border-radius: 999px;
        background: rgba(16, 185, 129, 0.16);
        color: #34D399;
        border: 1px solid rgba(52, 211, 153, 0.32);
    }
    .rec-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: inherit;
        margin-bottom: 0.5rem;
    }
    .rec-bar-bg {
        width: 100%;
        height: 7px;
        background: rgba(148, 163, 184, 0.22);
        border-radius: 999px;
        overflow: hidden;
        margin-bottom: 0.35rem;
    }
    .rec-bar-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #6366F1 0%, #10B981 100%);
        transform-origin: left center;
        animation: barGrow 0.75s cubic-bezier(0.22, 1, 0.36, 1) var(--delay, 0.1s) both;
    }
    .rec-score {
        font-size: 0.82rem;
        opacity: 0.78;
        color: inherit;
    }

    /* Sidebar brand box */
    .sidebar-brand {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.18), rgba(16, 185, 129, 0.14));
        background-size: 200% 200%;
        animation: heroGradient 10s ease infinite;
        border: 1px solid rgba(148, 163, 184, 0.24);
        border-radius: 14px;
        padding: 1rem 1rem 0.9rem 1rem;
        margin-bottom: 0.75rem;
    }
    .sidebar-stats {
        background: rgba(148, 163, 184, 0.07);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 12px;
        padding: 0.85rem 1rem;
        font-size: 0.84rem;
        line-height: 1.65;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

MODELS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")

SEGMENT_COLORS = {
    "High-Value": "#10B981",
    "Regular": "#3B82F6",
    "Occasional": "#F59E0B",
    "At-Risk": "#EF4444",
}

SEGMENT_ACTIONS = {
    "High-Value": "Reward with VIP early access, loyalty perks, and personalized concierge bundles.",
    "Regular": "Increase basket size with cross-sell product bundles and tiered free-shipping nudges.",
    "Occasional": "Build habit with second-purchase welcome incentives and category-based follow-ups.",
    "At-Risk": "Launch win-back campaigns with time-limited reactivation offers and popular bestsellers.",
}


@st.cache_resource
def load_artifacts():
    required_files = [
        "rfm_scaler.joblib",
        "kmeans_model.joblib",
        "cluster_metadata.json",
        "product_recommendations.json",
        "eda_summary.json",
        "rfm_segmented.csv",
    ]
    missing = [f for f in required_files if not os.path.exists(os.path.join(MODELS_DIR, f))]
    if missing:
        return None, missing

    scaler = joblib.load(os.path.join(MODELS_DIR, "rfm_scaler.joblib"))
    kmeans = joblib.load(os.path.join(MODELS_DIR, "kmeans_model.joblib"))
    with open(os.path.join(MODELS_DIR, "cluster_metadata.json"), "r", encoding="utf-8") as f:
        cluster_meta = json.load(f)
    with open(os.path.join(MODELS_DIR, "product_recommendations.json"), "r", encoding="utf-8") as f:
        product_recs = json.load(f)
    with open(os.path.join(MODELS_DIR, "eda_summary.json"), "r", encoding="utf-8") as f:
        eda_summary = json.load(f)
    rfm_df = pd.read_csv(os.path.join(MODELS_DIR, "rfm_segmented.csv"))

    return {
        "scaler": scaler,
        "kmeans": kmeans,
        "cluster_meta": cluster_meta,
        "product_recs": product_recs,
        "eda_summary": eda_summary,
        "rfm_df": rfm_df,
    }, []


def transparent_layout(fig, height=380):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=16, r=16, t=44, b=16),
        font=dict(family="Plus Jakarta Sans, sans-serif"),
    )
    fig.update_xaxes(showgrid=True, gridcolor="rgba(148, 163, 184, 0.14)")
    fig.update_yaxes(showgrid=True, gridcolor="rgba(148, 163, 184, 0.14)")
    return fig


artifacts, missing_files = load_artifacts()

if missing_files:
    st.error(
        "Model artifacts are missing in `./models/`: "
        + ", ".join(missing_files)
        + ". Please run `Shopper_Spectrum.ipynb` first."
    )
    st.stop()

scaler = artifacts["scaler"]
kmeans = artifacts["kmeans"]
cluster_meta = artifacts["cluster_meta"]
product_recs = artifacts["product_recs"]
eda_summary = artifacts["eda_summary"]
rfm_df = artifacts["rfm_df"]

# Sidebar Navigation
with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div style="font-size:1.28rem;font-weight:800;margin-bottom:0.2rem;">🛒 Shopper Spectrum</div>
            <div style="font-size:0.8rem;opacity:0.78;">Retail Intelligence & Recommender Suite</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    page = st.radio(
        "Navigation",
        ["Home", "Clustering", "Recommendation"],
        format_func=lambda x: {
            "Home": "🏠  Home Overview",
            "Clustering": "🎯  Customer Segmentation",
            "Recommendation": "✨  Product Recommender",
        }[x],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown(
        f"""
        <div class="sidebar-stats">
            <div style="font-weight:700;margin-bottom:0.35rem;">Model Snapshot</div>
            <div>• <b>Algorithm:</b> K-Means (k=4, Log-RFM)</div>
            <div>• <b>Silhouette Score:</b> {eda_summary["silhouette_score"]:.4f}</div>
            <div>• <b>Similarity:</b> Item-Based Cosine</div>
            <div>• <b>Customers:</b> {eda_summary["unique_customers"]:,}</div>
            <div>• <b>Catalog SKUs:</b> {eda_summary["unique_products"]:,}</div>
        </div>
        <div style="margin-top:0.85rem;">
            <div style="font-size:0.75rem;font-weight:700;text-transform:uppercase;letter-spacing:0.06em;opacity:0.7;margin-bottom:0.4rem;">
                Tech Stack
            </div>
            <div class="tech-strip" style="margin-top:0;">
                <span class="tech-badge" style="--badge-color:#3776AB;"><span class="tech-dot"></span>Python</span>
                <span class="tech-badge" style="--badge-color:#FF4B4B;"><span class="tech-dot"></span>Streamlit</span>
                <span class="tech-badge" style="--badge-color:#F7931E;"><span class="tech-dot"></span>Scikit-Learn</span>
                <span class="tech-badge" style="--badge-color:#150458;"><span class="tech-dot"></span>Pandas</span>
                <span class="tech-badge" style="--badge-color:#3F4F75;"><span class="tech-dot"></span>Plotly</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


TECH_BADGES = [
    ("#3776AB", "Python 3.14"),
    ("#FF4B4B", "Streamlit"),
    ("#F7931E", "Scikit-Learn"),
    ("#10B981", "Pandas & NumPy"),
    ("#6366F1", "Plotly"),
    ("#3B82F6", "K-Means RFM"),
    ("#EC4899", "Cosine Similarity"),
]


def render_hero(badge, title, subtitle, show_stack=False):
    stack_html = ""
    if show_stack:
        pills = "".join(
            f'<span class="tech-badge" style="--badge-color:{color};"><span class="tech-dot"></span>{label}</span>'
            for color, label in TECH_BADGES
        )
        stack_html = f'<div class="tech-strip">{pills}</div>'

    st.markdown(
        f"""
        <div class="hero-banner">
            <div class="hero-badge"><span class="live-dot"></span>{badge}</div>
            <h1 class="hero-title">{title}</h1>
            <p class="hero-subtitle">{subtitle}</p>
            {stack_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_home():
    render_hero(
        "E-COMMERCE ANALYTICS OVERVIEW",
        "🛒 Shopper Spectrum Analytics",
        "Uncover customer purchasing behavior with RFM clustering and collaborative filtering product intelligence.",
        show_stack=True,
    )

    c1, c2, c3, c4 = st.columns(4)
    kpis = [
        ("#6366F1", "Cleaned Transactions", f"{eda_summary['cleaned_rows']:,}", f"From {eda_summary['raw_rows']:,} raw records"),
        ("#10B981", "Customers Segmented", f"{eda_summary['unique_customers']:,}", f"Across {eda_summary['unique_countries']} countries"),
        ("#F59E0B", "Catalog Products", f"{eda_summary['unique_products']:,}", f"{eda_summary['unique_invoices']:,} unique invoices"),
        ("#3B82F6", "Total Revenue", f"£{eda_summary['total_revenue'] / 1e6:.2f}M", "Dec 2022 – Dec 2023"),
    ]
    for idx, (col, (accent, label, val, sub)) in enumerate(zip([c1, c2, c3, c4], kpis)):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card" style="--accent: {accent}; --delay: {idx * 0.07:.2f}s;">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{val}</div>
                    <div class="kpi-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("#### Customer Segment Playbook")
    profiles_df = pd.DataFrame(cluster_meta["cluster_profiles"]).sort_values("MonetaryMean", ascending=False)

    seg_cols = st.columns(4)
    for idx, (col, (_, row)) in enumerate(zip(seg_cols, profiles_df.iterrows())):
        seg = row["Segment"]
        color = SEGMENT_COLORS.get(seg, "#6366F1")
        with col:
            st.markdown(
                f"""
                <div class="seg-card" style="--seg-color: {color}; --delay: {0.12 + idx * 0.07:.2f}s;">
                    <div class="seg-pill" style="background: {color}22; color: {color}; border: 1px solid {color}55;">
                        Cluster #{int(row['Cluster'])} • {row['Share (%)']:.1f}%
                    </div>
                    <div class="seg-name">{seg}</div>
                    <div class="seg-metrics">
                        <b>{int(row['CustomerCount']):,}</b> customers<br/>
                        Avg R: <b>{row['RecencyMean']:.0f}d</b> • F: <b>{row['FrequencyMean']:.1f}</b> • M: <b>£{row['MonetaryMean']:,.0f}</b>
                    </div>
                    <div class="seg-desc">{SEGMENT_ACTIONS.get(seg, '')}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)

    tab_seg, tab_rev, tab_prod = st.tabs(
        ["📊 Segment Distribution", "📈 Monthly Revenue & Orders", "🏆 Top-Selling Products"]
    )

    with tab_seg:
        col_a, col_b = st.columns([1.15, 1])
        with col_a:
            fig_bar = px.bar(
                profiles_df,
                x="Segment",
                y="CustomerCount",
                color="Segment",
                color_discrete_map=SEGMENT_COLORS,
                text="CustomerCount",
                title="Customer Count by RFM Segment",
            )
            fig_bar.update_traces(texttemplate="%{text:,}", textposition="outside")
            fig_bar.update_layout(showlegend=False, xaxis_title="", yaxis_title="Customers")
            st.plotly_chart(transparent_layout(fig_bar, 370), use_container_width=True)
        with col_b:
            fig_pie = px.pie(
                profiles_df,
                names="Segment",
                values="CustomerCount",
                color="Segment",
                color_discrete_map=SEGMENT_COLORS,
                hole=0.52,
                title="Customer Base Share (%)",
            )
            fig_pie.update_traces(textinfo="percent+label")
            st.plotly_chart(transparent_layout(fig_pie, 370), use_container_width=True)

    with tab_rev:
        monthly_df = pd.DataFrame(eda_summary["monthly_trends"])
        fig_rev = go.Figure()
        fig_rev.add_trace(
            go.Bar(
                x=monthly_df["YearMonth"],
                y=monthly_df["Orders"],
                name="Orders",
                marker_color="rgba(99, 102, 241, 0.35)",
                yaxis="y2",
            )
        )
        fig_rev.add_trace(
            go.Scatter(
                x=monthly_df["YearMonth"],
                y=monthly_df["Revenue"],
                name="Revenue (£)",
                mode="lines+markers",
                line=dict(color="#10B981", width=3),
                marker=dict(size=7),
            )
        )
        fig_rev.update_layout(
            title="Monthly Revenue (£) vs. Order Volume",
            yaxis=dict(title="Revenue (£)"),
            yaxis2=dict(title="Unique Orders", overlaying="y", side="right", showgrid=False),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
        st.plotly_chart(transparent_layout(fig_rev, 400), use_container_width=True)

    with tab_prod:
        top_prod_df = pd.DataFrame(eda_summary["top_products"])
        metric_choice = st.radio(
            "Rank top 10 products by:",
            ["OrderCount", "TotalRevenue", "TotalQuantity"],
            format_func=lambda m: {
                "OrderCount": "Order Frequency",
                "TotalRevenue": "Total Revenue (£)",
                "TotalQuantity": "Units Sold",
            }[m],
            horizontal=True,
        )
        sorted_prod = top_prod_df.sort_values(metric_choice, ascending=True)
        fig_prod = px.bar(
            sorted_prod,
            x=metric_choice,
            y="Description",
            orientation="h",
            color=metric_choice,
            color_continuous_scale="Viridis",
            title="Top 10 Products Performance",
        )
        fig_prod.update_layout(coloraxis_showscale=False, yaxis_title="")
        st.plotly_chart(transparent_layout(fig_prod, 410), use_container_width=True)


def render_clustering():
    render_hero(
        "REAL-TIME RFM SEGMENTATION",
        "Customer Segmentation",
        "Enter customer Recency, Frequency, and Monetary behavior or try a persona preset to predict their segment.",
    )

    # Initialize session state for quick presets
    if "rfm_recency" not in st.session_state:
        st.session_state.rfm_recency = 45
        st.session_state.rfm_frequency = 5
        st.session_state.rfm_monetary = 1500.0

    st.markdown("**Quick Persona Presets:**")
    p1, p2, p3, p4 = st.columns(4)
    presets = [
        (p1, "💎 VIP Shopper", 8, 18, 9500.0),
        (p2, "🛍️ Steady Regular", 45, 5, 1500.0),
        (p3, "🌱 Occasional Buyer", 18, 2, 420.0),
        (p4, "⚠️ Dormant / At-Risk", 240, 1, 220.0),
    ]
    for col, label, r_v, f_v, m_v in presets:
        with col:
            if st.button(label, use_container_width=True):
                st.session_state.rfm_recency = r_v
                st.session_state.rfm_frequency = f_v
                st.session_state.rfm_monetary = m_v

    st.markdown("<div style='height:0.4rem;'></div>", unsafe_allow_html=True)
    col_form, col_viz = st.columns([1, 1.25], gap="large")

    with col_form:
        with st.container(border=True):
            st.markdown("#### Customer RFM Inputs")
            recency = st.number_input(
                "Recency (days since last purchase)",
                min_value=0,
                max_value=3650,
                key="rfm_recency",
                step=1,
                help="Lower days = more recent purchase.",
            )
            frequency = st.number_input(
                "Frequency (number of purchases)",
                min_value=1,
                max_value=5000,
                key="rfm_frequency",
                step=1,
                help="Total unique invoices placed by the customer.",
            )
            monetary = st.number_input(
                "Monetary (total spend £)",
                min_value=0.0,
                max_value=10000000.0,
                key="rfm_monetary",
                step=50.0,
                format="%.2f",
                help="Cumulative customer spend across all purchases.",
            )

            predict_clicked = st.button("Predict Segment", type="primary", use_container_width=True)

        # Compute live prediction for the active RFM inputs
        X_input = np.array([[recency, frequency, monetary]], dtype=float)
        if cluster_meta.get("transform") == "log1p":
            X_input = np.log1p(X_input)
        X_scaled = scaler.transform(X_input)
        cluster_id = int(kmeans.predict(X_scaled)[0])
        segment_label = cluster_meta["segment_map"][str(cluster_id)]
        description = cluster_meta["segment_descriptions"].get(segment_label, "")
        action_tip = SEGMENT_ACTIONS.get(segment_label, "")
        color = SEGMENT_COLORS.get(segment_label, "#6366F1")

        # Percentile comparisons against segmented customer base
        rec_pct = float((rfm_df["Recency"] >= recency).mean() * 100)
        freq_pct = float((rfm_df["Frequency"] <= frequency).mean() * 100)
        mon_pct = float((rfm_df["Monetary"] <= monetary).mean() * 100)

        st.markdown(
            f"""
            <div class="result-card" style="--seg-color: {color};">
                <div class="result-kicker" style="color: {color};">
                    Predicted Cluster #{cluster_id}
                </div>
                <div class="result-title">{segment_label}</div>
                <div class="result-body">
                    {description}<br/><br/>
                    <b>Recommended Action:</b> {action_tip}<br/><br/>
                    <span style="opacity:0.8;font-size:0.84rem;">
                        📊 <b>Benchmark vs. 4,338 Customers:</b>
                        More recent than <b>{rec_pct:.0f}%</b> •
                        More frequent than <b>{freq_pct:.0f}%</b> •
                        Higher spend than <b>{mon_pct:.0f}%</b>
                    </span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_viz:
        tab_scatter, tab_radar = st.tabs(["🗺️ Segment Map", "🕸️ Centroid Profile Comparison"])

        with tab_scatter:
            sample_rfm = rfm_df.sample(min(1500, len(rfm_df)), random_state=42)
            fig = px.scatter(
                sample_rfm,
                x="Recency",
                y="Monetary",
                color="Segment",
                color_discrete_map=SEGMENT_COLORS,
                opacity=0.62,
                log_y=True,
                title="Input Customer Position vs. RFM Segments",
                hover_data=["Frequency"],
            )
            fig.add_trace(
                go.Scatter(
                    x=[recency],
                    y=[max(monetary, 1.0)],
                    mode="markers+text",
                    marker=dict(size=17, color="#FACC15", symbol="star", line=dict(width=2, color="#111827")),
                    name="Input Customer",
                    text=["Selected"],
                    textposition="top center",
                )
            )
            fig.update_layout(
                legend=dict(orientation="h", yanchor="top", y=-0.16, xanchor="center", x=0.5),
            )
            fig_scatter = transparent_layout(fig, 460)
            fig_scatter.update_layout(margin=dict(l=16, r=16, t=48, b=56))
            st.plotly_chart(fig_scatter, use_container_width=True)

        with tab_radar:
            profiles_df = pd.DataFrame(cluster_meta["cluster_profiles"])
            row_seg = profiles_df[profiles_df["Segment"] == segment_label].iloc[0]
            metrics = ["Recency Score", "Frequency", "Monetary"]

            # Normalize to 0-100 scale relative to 95th percentile for readable radar
            r_cap = float(rfm_df["Recency"].quantile(0.95))
            f_cap = float(rfm_df["Frequency"].quantile(0.95))
            m_cap = float(rfm_df["Monetary"].quantile(0.95))

            def to_radar_vals(r_val, f_val, m_val):
                r_score = max(0.0, min(100.0, (1.0 - r_val / max(r_cap, 1.0)) * 100.0))
                f_score = max(0.0, min(100.0, (f_val / max(f_cap, 1.0)) * 100.0))
                m_score = max(0.0, min(100.0, (m_val / max(m_cap, 1.0)) * 100.0))
                return [r_score, f_score, m_score]

            fig_radar = go.Figure()
            fig_radar.add_trace(
                go.Scatterpolar(
                    r=to_radar_vals(row_seg["RecencyMean"], row_seg["FrequencyMean"], row_seg["MonetaryMean"]),
                    theta=metrics,
                    fill="toself",
                    name=f"{segment_label} Avg",
                    line=dict(color=color, width=2),
                )
            )
            fig_radar.add_trace(
                go.Scatterpolar(
                    r=to_radar_vals(recency, frequency, monetary),
                    theta=metrics,
                    fill="toself",
                    name="Input Customer",
                    line=dict(color="#FACC15", width=2.5),
                )
            )
            fig_radar.update_layout(
                polar=dict(
                    bgcolor="rgba(0,0,0,0)",
                    radialaxis=dict(visible=True, range=[0, 100], gridcolor="rgba(148,163,184,0.22)"),
                ),
                title="Normalized RFM Strength (Higher = Better)",
            )
            st.plotly_chart(transparent_layout(fig_radar, 440), use_container_width=True)


def render_recommendation():
    render_hero(
        "ITEM-BASED COLLABORATIVE FILTERING",
        "Product Recommender",
        "Discover co-purchased products ranked by Cosine Similarity across 18,532 retail orders.",
    )

    all_products = sorted(product_recs.keys())
    catalog_placeholder = "-- Browse catalog (3,866 SKUs) --"

    if "pending_rec_query" in st.session_state:
        picked_pending = st.session_state.pop("pending_rec_query")
        st.session_state.rec_query = picked_pending
        st.session_state.active_rec_query = picked_pending
    if "rec_query" not in st.session_state:
        st.session_state.rec_query = "GREEN VINTAGE SPOT BEAKER"
    if "active_rec_query" not in st.session_state:
        st.session_state.active_rec_query = st.session_state.rec_query
    if "catalog_pick" not in st.session_state:
        st.session_state.catalog_pick = catalog_placeholder

    def on_text_submit():
        st.session_state.active_rec_query = st.session_state.rec_query.strip().upper()

    def on_catalog_pick():
        picked = st.session_state.catalog_pick
        if picked != catalog_placeholder:
            st.session_state.rec_query = picked
            st.session_state.active_rec_query = picked
            st.session_state.catalog_pick = catalog_placeholder

    st.markdown("**Popular Quick-Try Products:**")
    sample_items = [
        "GREEN VINTAGE SPOT BEAKER",
        "WHITE HANGING HEART T-LIGHT HOLDER",
        "REGENCY CAKESTAND 3 TIER",
        "JUMBO BAG RED RETROSPOT",
        "PARTY BUNTING",
    ]
    chip_cols = st.columns(len(sample_items))
    for col, item in zip(chip_cols, sample_items):
        with col:
            short_label = item.title() if len(item) <= 22 else item[:20].title() + "…"
            if st.button(short_label, key=f"chip_{item}", use_container_width=True, help=item):
                st.session_state.rec_query = item
                st.session_state.active_rec_query = item

    st.markdown("<div style='height:0.35rem;'></div>", unsafe_allow_html=True)
    with st.container(border=True):
        c_in, c_pick, c_n = st.columns([1.45, 1.25, 0.7])
        with c_in:
            product_input = st.text_input(
                "Enter Product Name",
                key="rec_query",
                on_change=on_text_submit,
                placeholder="e.g., GREEN VINTAGE SPOT BEAKER",
            )
        with c_pick:
            st.selectbox(
                "Or select from catalog (3,866 SKUs)",
                options=[catalog_placeholder] + all_products,
                key="catalog_pick",
                on_change=on_catalog_pick,
            )
        with c_n:
            top_n = st.slider("Results", min_value=3, max_value=10, value=5)

        btn_col, info_col = st.columns([1, 2.2])
        with btn_col:
            recommend_clicked = st.button("Get Recommendations", type="primary", use_container_width=True)
        with info_col:
            st.caption("Type a product name (or keyword) and click **Get Recommendations**, or pick from the catalog.")

    if recommend_clicked:
        st.session_state.active_rec_query = product_input.strip().upper()

    query = st.session_state.active_rec_query.strip().upper()

    if not query:
        st.warning("Please enter or select a product name, then click **Get Recommendations**.")
        return

    if query not in product_recs:
        tokens = [t for t in query.split() if t]
        token_matches = [p for p in all_products if all(t in p for t in tokens)] if tokens else []
        substring_matches = [p for p in all_products if query in p]
        close_matches = difflib.get_close_matches(query, all_products, n=6, cutoff=0.45)
        suggestions = list(dict.fromkeys(substring_matches[:6] + token_matches[:6] + close_matches))[:6]
        if suggestions:
            st.warning(f"Exact product `{query}` not found. Click a closest match below:")
            s_cols = st.columns(min(3, len(suggestions)))
            for idx, s in enumerate(suggestions):
                with s_cols[idx % 3]:
                    if st.button(s, key=f"sugg_{idx}", use_container_width=True):
                        st.session_state.pending_rec_query = s
                        st.rerun()
        else:
            st.error(f"No matching product found for `{query}`. Try picking from the catalog dropdown.")
        return

    recs = product_recs[query][:top_n]
    st.markdown(f"#### Top {top_n} Similar Products for `{query}`")

    col_cards, col_chart = st.columns([1.15, 1], gap="large")

    with col_cards:
        for rank, item in enumerate(recs, start=1):
            score = item["score"]
            pct = min(max(score * 100, 0), 100)
            tier = "Strong Match" if score >= 0.85 else ("High Affinity" if score >= 0.55 else "Related Item")
            st.markdown(
                f"""
                <div class="rec-card" style="--delay: {(rank - 1) * 0.06:.2f}s;">
                    <div class="rec-top">
                        <span class="rec-rank">Recommendation #{rank}</span>
                        <span class="rec-badge">{tier} • {pct:.1f}%</span>
                    </div>
                    <div class="rec-title">{item["product"]}</div>
                    <div class="rec-bar-bg">
                        <div class="rec-bar-fill" style="width: {pct:.1f}%; --delay: {0.1 + (rank - 1) * 0.06:.2f}s;"></div>
                    </div>
                    <div class="rec-score">Cosine Similarity Score: <b>{score:.4f}</b></div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("**Explore recommendations for a suggested item:**")
        exp_cols = st.columns(min(3, len(recs)))
        for idx, item in enumerate(recs[:3]):
            with exp_cols[idx]:
                prod_name = item["product"]
                short = prod_name.title() if len(prod_name) <= 20 else prod_name[:18].title() + "…"
                if st.button(f"🔍 {short}", key=f"exp_{idx}_{prod_name}", use_container_width=True, help=prod_name):
                    st.session_state.pending_rec_query = prod_name
                    st.rerun()

    with col_chart:
        rec_df = pd.DataFrame(recs).iloc[::-1]
        fig_rec = px.bar(
            rec_df,
            x="score",
            y="product",
            orientation="h",
            text="score",
            color="score",
            color_continuous_scale=["#6366F1", "#10B981"],
            title="Similarity Score Comparison",
        )
        fig_rec.update_traces(texttemplate="%{text:.4f}", textposition="outside", cliponaxis=False)
        fig_rec.update_layout(
            coloraxis_showscale=False,
            xaxis_title="Cosine Similarity",
            yaxis_title="",
            xaxis_range=[0, max(rec_df["score"].max() * 1.24, 0.25)],
        )
        fig_rec_layout = transparent_layout(fig_rec, max(360, top_n * 68))
        fig_rec_layout.update_layout(margin=dict(l=16, r=44, t=48, b=16))
        st.plotly_chart(fig_rec_layout, use_container_width=True)


if page == "Home":
    render_home()
elif page == "Clustering":
    render_clustering()
elif page == "Recommendation":
    render_recommendation()
