"""Bank Customer Analysis Dashboard - Streamlit Application."""

from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------------------------
# PAGE CONFIGURATION & THEME STYLING
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Bank Customer Analysis Dashboard",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

COLORS = {
    "bg": "#092448",
    "card": "#12345A",
    "gold": "#D4AF37",
    "white": "#FFFFFF",
    "blue": "#64B5F6",
    "red": "#EF6C6C",
    "muted": "#B0C4DE",
}

st.markdown(
    f"""
    <style>
        .stApp {{
            background-color: {COLORS['bg']};
            color: {COLORS['white']};
        }}
        section[data-testid="stSidebar"] {{
            background-color: {COLORS['card']};
            border-right: 1px solid rgba(212, 175, 55, 0.35);
        }}
        section[data-testid="stSidebar"] * {{
            color: {COLORS['white']};
        }}
        .kpi-card {{
            background-color: {COLORS['card']};
            border: 1px solid rgba(212, 175, 55, 0.4);
            border-left: 4px solid {COLORS['gold']};
            border-radius: 10px;
            padding: 16px 18px;
            margin-bottom: 12px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25);
        }}
        .kpi-label {{
            font-size: 0.85rem;
            color: {COLORS['muted']};
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 4px;
        }}
        .kpi-value {{
            font-size: 1.65rem;
            font-weight: 700;
            color: {COLORS['white']};
        }}
        .kpi-sub {{
            font-size: 0.8rem;
            color: {COLORS['gold']};
            margin-top: 4px;
        }}
        .section-header {{
            color: {COLORS['gold']};
            font-size: 1.25rem;
            font-weight: 700;
            border-bottom: 1px solid rgba(212, 175, 55, 0.35);
            padding-bottom: 6px;
            margin: 18px 0 12px 0;
        }}
        .insight-box {{
            background-color: {COLORS['card']};
            border: 1px solid rgba(100, 181, 246, 0.35);
            border-radius: 8px;
            padding: 14px 18px;
            margin-top: 10px;
            color: {COLORS['white']};
        }}
        div[data-testid="stDownloadButton"] > button {{
            background-color: {COLORS['gold']};
            color: {COLORS['bg']};
            font-weight: 700;
            border: none;
            border-radius: 6px;
        }}
        div[data-testid="stDownloadButton"] > button:hover {{
            background-color: #e5c158;
            color: {COLORS['bg']};
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# DATA LOADING & AGGREGATION HELPERS
# ---------------------------------------------------------------------------
@st.cache_data
def load_data() -> pd.DataFrame:
    """Load dataset from relative path and derive safe analytical segments."""
    data_path = Path(__file__).resolve().parent / "dataset" / "Bank Customer Churn Prediction.csv"
    df = pd.read_csv(data_path)

    # Derive analytical categories (no raw customer_id exposed in UI)
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 29, 44, 59, 120],
        labels=["Under 30", "30-44", "45-59", "60+"],
    ).astype(str)

    df["balance_tier"] = pd.cut(
        df["balance"],
        bins=[-1, 0, 50000, 120000, df["balance"].max() + 1],
        labels=["Zero Balance ($0)", "Low ($1-$50k)", "Medium ($50k-$120k)", "High (>$120k)"],
    ).astype(str)

    df["churn_status"] = df["churn"].map({0: "Retained", 1: "Churned"})
    df["activity_status"] = df["active_member"].map({1: "Active", 0: "Inactive"})
    df["credit_card_status"] = df["credit_card"].map({1: "Has Credit Card", 0: "No Credit Card"})
    return df


def render_kpi_card(label: str, value: str, subtext: str = "") -> None:
    """Render a styled banking KPI card."""
    sub_html = f'<div class="kpi-sub">{subtext}</div>' if subtext else ""
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_plotly(fig: go.Figure, title: str = "") -> go.Figure:
    """Apply consistent navy/gold/white banking theme to Plotly figures."""
    fig.update_layout(
        title=dict(text=title, font=dict(color=COLORS["gold"], size=16)),
        paper_bgcolor=COLORS["card"],
        plot_bgcolor=COLORS["card"],
        font=dict(color=COLORS["white"]),
        legend=dict(
            bgcolor="rgba(9, 36, 72, 0.6)",
            bordercolor="rgba(212, 175, 55, 0.3)",
            borderwidth=1,
            font=dict(color=COLORS["white"]),
        ),
        margin=dict(l=40, r=25, t=55, b=40),
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,0.08)", zerolinecolor="rgba(255,255,255,0.15)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,0.08)", zerolinecolor="rgba(255,255,255,0.15)")
    return fig


def download_aggregated_csv(df_agg: pd.DataFrame, filename: str, label: str) -> None:
    """Provide a download button for aggregated (non-PII) tables."""
    csv_bytes = df_agg.to_csv(index=False).encode("utf-8")
    st.download_button(label=label, data=csv_bytes, file_name=filename, mime="text/csv")


# ---------------------------------------------------------------------------
# LOAD & FILTER DATA
# ---------------------------------------------------------------------------
raw_df = load_data()

st.sidebar.markdown("## 🏦 Bank Customer Analysis")
page = st.sidebar.radio(
    "Navigation",
    [
        "Customer Dashboard",
        "Account Balance Analysis",
        "Customer Segmentation",
        "Customer Demographics",
    ],
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Filters")

country_options = sorted(raw_df["country"].unique().tolist())
selected_countries = st.sidebar.multiselect("Country", country_options, default=country_options)

gender_options = sorted(raw_df["gender"].unique().tolist())
selected_genders = st.sidebar.multiselect("Gender", gender_options, default=gender_options)

age_group_order = ["Under 30", "30-44", "45-59", "60+"]
selected_age_groups = st.sidebar.multiselect("Age Group", age_group_order, default=age_group_order)

churn_filter = st.sidebar.selectbox("Churn Status", ["All", "Retained Only", "Churned Only"])

filtered_df = raw_df[
    raw_df["country"].isin(selected_countries)
    & raw_df["gender"].isin(selected_genders)
    & raw_df["age_group"].isin(selected_age_groups)
].copy()

if churn_filter == "Retained Only":
    filtered_df = filtered_df[filtered_df["churn"] == 0]
elif churn_filter == "Churned Only":
    filtered_df = filtered_df[filtered_df["churn"] == 1]

st.sidebar.markdown("---")
st.sidebar.caption(
    "Privacy Notice: Individual customer IDs and customer-level financial records are excluded. "
    "All views display aggregated portfolio metrics only."
)

# Header
st.markdown(
    f"""
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <div>
            <h1 style="margin:0; color:{COLORS['white']};">🏦 Bank Customer Analysis Dashboard</h1>
            <p style="margin:2px 0 0 0; color:{COLORS['muted']};">
                Interactive portfolio intelligence across 10,000 retail banking customers
            </p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if filtered_df.empty:
    st.warning("No records match the selected filters. Please adjust your sidebar filters.")
    st.stop()

# Common KPIs
total_customers = len(filtered_df)
total_balance = filtered_df["balance"].sum()
avg_balance = filtered_df["balance"].mean()
churn_rate = filtered_df["churn"].mean() * 100
active_rate = filtered_df["active_member"].mean() * 100
avg_credit_score = filtered_df["credit_score"].mean()


# ---------------------------------------------------------------------------
# PAGE 1: CUSTOMER DASHBOARD
# ---------------------------------------------------------------------------
if page == "Customer Dashboard":
    st.markdown('<div class="section-header">Executive Portfolio Overview</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("Total Customers", f"{total_customers:,}", f"Active Rate: {active_rate:.1f}%")
    with c2:
        render_kpi_card("Total Account Balance", f"${total_balance:,.0f}", f"Avg: ${avg_balance:,.2f}")
    with c3:
        render_kpi_card("Churn Rate", f"{churn_rate:.2f}%", f"{int(filtered_df['churn'].sum()):,} Churned")
    with c4:
        render_kpi_card("Avg Credit Score", f"{avg_credit_score:.1f}", f"Avg Age: {filtered_df['age'].mean():.1f} yrs")

    col_left, col_right = st.columns(2)

    with col_left:
        country_agg = (
            filtered_df.groupby("country", as_index=False)
            .agg(customers=("churn", "count"), churn_rate=("churn", lambda s: round(s.mean() * 100, 2)))
            .sort_values("customers", ascending=False)
        )
        fig_country = px.bar(
            country_agg,
            x="country",
            y="customers",
            color="churn_rate",
            text="customers",
            color_continuous_scale=[COLORS["blue"], COLORS["gold"], COLORS["red"]],
            labels={"country": "Country", "customers": "Customers", "churn_rate": "Churn Rate (%)"},
        )
        fig_country.update_traces(texttemplate="%{text:,}", textposition="outside")
        st.plotly_chart(style_plotly(fig_country, "Customers & Churn Rate by Country"), use_container_width=True)

    with col_right:
        churn_counts = filtered_df["churn_status"].value_counts().reset_index()
        churn_counts.columns = ["Status", "Customers"]
        fig_churn = px.pie(
            churn_counts,
            names="Status",
            values="Customers",
            hole=0.55,
            color="Status",
            color_discrete_map={"Retained": COLORS["blue"], "Churned": COLORS["red"]},
        )
        fig_churn.update_traces(textinfo="percent+label+value")
        st.plotly_chart(style_plotly(fig_churn, "Customer Retention vs. Churn"), use_container_width=True)

    col_b1, col_b2 = st.columns(2)
    with col_b1:
        prod_agg = (
            filtered_df.groupby("products_number", as_index=False)
            .agg(
                customers=("churn", "count"),
                churn_rate=("churn", lambda s: round(s.mean() * 100, 2)),
            )
            .sort_values("products_number")
        )
        prod_agg["products_number"] = prod_agg["products_number"].astype(str)
        fig_prod = px.bar(
            prod_agg,
            x="products_number",
            y="churn_rate",
            text="churn_rate",
            color_discrete_sequence=[COLORS["gold"]],
            labels={"products_number": "Number of Products", "churn_rate": "Churn Rate (%)"},
        )
        fig_prod.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        st.plotly_chart(style_plotly(fig_prod, "Churn Rate by Number of Products"), use_container_width=True)

    with col_b2:
        act_agg = (
            filtered_df.groupby("activity_status", as_index=False)
            .agg(
                customers=("churn", "count"),
                churn_rate=("churn", lambda s: round(s.mean() * 100, 2)),
                avg_balance=("balance", "mean"),
            )
        )
        fig_act = px.bar(
            act_agg,
            x="activity_status",
            y="churn_rate",
            color="activity_status",
            text="churn_rate",
            color_discrete_map={"Active": COLORS["blue"], "Inactive": COLORS["red"]},
            labels={"activity_status": "Membership Status", "churn_rate": "Churn Rate (%)"},
        )
        fig_act.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        st.plotly_chart(style_plotly(fig_act, "Churn Rate: Active vs. Inactive Members"), use_container_width=True)

    st.markdown('<div class="section-header">Aggregated Country Summary</div>', unsafe_allow_html=True)
    summary_table = (
        filtered_df.groupby("country", as_index=False)
        .agg(
            Total_Customers=("churn", "count"),
            Active_Customers=("active_member", "sum"),
            Churned_Customers=("churn", "sum"),
            Churn_Rate_Pct=("churn", lambda s: round(s.mean() * 100, 2)),
            Total_Balance=("balance", lambda s: round(s.sum(), 2)),
            Avg_Balance=("balance", lambda s: round(s.mean(), 2)),
            Avg_Credit_Score=("credit_score", lambda s: round(s.mean(), 1)),
        )
        .sort_values("Total_Customers", ascending=False)
    )
    st.dataframe(summary_table, use_container_width=True, hide_index=True)
    download_aggregated_csv(summary_table, "country_portfolio_summary.csv", "Download Aggregated Country Summary (CSV)")


# ---------------------------------------------------------------------------
# PAGE 2: ACCOUNT BALANCE ANALYSIS
# ---------------------------------------------------------------------------
elif page == "Account Balance Analysis":
    st.markdown('<div class="section-header">Account Balance & Deposit Intelligence</div>', unsafe_allow_html=True)

    zero_bal_count = int((filtered_df["balance"] == 0).sum())
    zero_bal_pct = (zero_bal_count / total_customers) * 100
    median_balance = filtered_df["balance"].median()
    max_balance = filtered_df["balance"].max()

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("Total Deposits", f"${total_balance:,.0f}", "Filtered Portfolio")
    with c2:
        render_kpi_card("Average Balance", f"${avg_balance:,.2f}", f"Median: ${median_balance:,.2f}")
    with c3:
        render_kpi_card("Zero-Balance Accounts", f"{zero_bal_count:,}", f"{zero_bal_pct:.1f}% of Selection")
    with c4:
        render_kpi_card("Peak Balance", f"${max_balance:,.2f}", "Max Account Balance")

    col1, col2 = st.columns(2)
    with col1:
        fig_hist = px.histogram(
            filtered_df,
            x="balance",
            nbins=30,
            color="churn_status",
            color_discrete_map={"Retained": COLORS["blue"], "Churned": COLORS["red"]},
            labels={"balance": "Account Balance ($)", "churn_status": "Status"},
            barmode="overlay",
            opacity=0.75,
        )
        st.plotly_chart(style_plotly(fig_hist, "Account Balance Distribution by Churn Status"), use_container_width=True)

    with col2:
        fig_box = px.box(
            filtered_df,
            x="country",
            y="balance",
            color="country",
            color_discrete_sequence=[COLORS["blue"], COLORS["gold"], COLORS["red"]],
            labels={"country": "Country", "balance": "Account Balance ($)"},
        )
        st.plotly_chart(style_plotly(fig_box, "Account Balance Spread by Country"), use_container_width=True)

    tier_order = ["Zero Balance ($0)", "Low ($1-$50k)", "Medium ($50k-$120k)", "High (>$120k)"]
    tier_agg = (
        filtered_df.groupby("balance_tier", as_index=False)
        .agg(
            Customers=("churn", "count"),
            Total_Balance=("balance", lambda s: round(s.sum(), 2)),
            Avg_Balance=("balance", lambda s: round(s.mean(), 2)),
            Churn_Rate_Pct=("churn", lambda s: round(s.mean() * 100, 2)),
        )
    )
    tier_agg["order"] = tier_agg["balance_tier"].apply(lambda x: tier_order.index(x) if x in tier_order else 99)
    tier_agg = tier_agg.sort_values("order").drop(columns=["order"])

    fig_tier = px.bar(
        tier_agg,
        x="balance_tier",
        y="Total_Balance",
        color="Churn_Rate_Pct",
        text="Customers",
        color_continuous_scale=[COLORS["blue"], COLORS["gold"], COLORS["red"]],
        labels={"balance_tier": "Balance Tier", "Total_Balance": "Total Balance ($)", "Churn_Rate_Pct": "Churn Rate (%)"},
    )
    fig_tier.update_traces(texttemplate="%{text:,} cust", textposition="outside")
    st.plotly_chart(style_plotly(fig_tier, "Total Balance & Customer Count by Balance Tier"), use_container_width=True)

    st.dataframe(tier_agg, use_container_width=True, hide_index=True)
    download_aggregated_csv(tier_agg, "balance_tier_summary.csv", "Download Balance Tier Summary (CSV)")


# ---------------------------------------------------------------------------
# PAGE 3: CUSTOMER SEGMENTATION
# ---------------------------------------------------------------------------
elif page == "Customer Segmentation":
    st.markdown('<div class="section-header">Behavioral & Product Segmentation</div>', unsafe_allow_html=True)

    multi_prod_pct = (filtered_df["products_number"] > 1).mean() * 100
    cc_pct = filtered_df["credit_card"].mean() * 100
    inactive_churn = (
        filtered_df[filtered_df["active_member"] == 0]["churn"].mean() * 100
        if (filtered_df["active_member"] == 0).any()
        else 0.0
    )
    active_churn = (
        filtered_df[filtered_df["active_member"] == 1]["churn"].mean() * 100
        if (filtered_df["active_member"] == 1).any()
        else 0.0
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("Active Member Rate", f"{active_rate:.1f}%", f"Churn: {active_churn:.2f}%")
    with c2:
        render_kpi_card("Inactive Churn Rate", f"{inactive_churn:.2f}%", "Retention Risk Segment")
    with c3:
        render_kpi_card("Multi-Product Adoption", f"{multi_prod_pct:.1f}%", "2+ Banking Products")
    with c4:
        render_kpi_card("Credit Card Penetration", f"{cc_pct:.1f}%", "Cardholders")

    col1, col2 = st.columns(2)
    with col1:
        seg_matrix = (
            filtered_df.groupby(["activity_status", "churn_status"], as_index=False)
            .agg(customers=("churn", "count"))
        )
        fig_seg = px.bar(
            seg_matrix,
            x="activity_status",
            y="customers",
            color="churn_status",
            barmode="group",
            text="customers",
            color_discrete_map={"Retained": COLORS["blue"], "Churned": COLORS["red"]},
            labels={"activity_status": "Activity Status", "customers": "Customers", "churn_status": "Status"},
        )
        fig_seg.update_traces(texttemplate="%{text:,}", textposition="outside")
        st.plotly_chart(style_plotly(fig_seg, "Active vs. Inactive Customers by Churn"), use_container_width=True)

    with col2:
        prod_seg = (
            filtered_df.groupby(["products_number", "churn_status"], as_index=False)
            .agg(customers=("churn", "count"))
        )
        prod_seg["products_number"] = prod_seg["products_number"].astype(str)
        fig_prod_seg = px.bar(
            prod_seg,
            x="products_number",
            y="customers",
            color="churn_status",
            barmode="stack",
            text="customers",
            color_discrete_map={"Retained": COLORS["blue"], "Churned": COLORS["red"]},
            labels={"products_number": "Number of Products", "customers": "Customers", "churn_status": "Status"},
        )
        st.plotly_chart(style_plotly(fig_prod_seg, "Product Holdings & Churn Breakdown"), use_container_width=True)

    seg_table = (
        filtered_df.groupby(["balance_tier", "activity_status"], as_index=False)
        .agg(
            Customers=("churn", "count"),
            Avg_Balance=("balance", lambda s: round(s.mean(), 2)),
            Avg_Products=("products_number", lambda s: round(s.mean(), 2)),
            Churn_Rate_Pct=("churn", lambda s: round(s.mean() * 100, 2)),
        )
        .sort_values("Churn_Rate_Pct", ascending=False)
    )
    st.markdown('<div class="section-header">Segment Risk & Engagement Table</div>', unsafe_allow_html=True)
    st.dataframe(seg_table, use_container_width=True, hide_index=True)
    download_aggregated_csv(seg_table, "customer_segmentation_summary.csv", "Download Segmentation Summary (CSV)")


# ---------------------------------------------------------------------------
# PAGE 4: CUSTOMER DEMOGRAPHICS
# ---------------------------------------------------------------------------
elif page == "Customer Demographics":
    st.markdown('<div class="section-header">Customer Demographic Profile</div>', unsafe_allow_html=True)

    female_pct = (filtered_df["gender"] == "Female").mean() * 100
    male_pct = (filtered_df["gender"] == "Male").mean() * 100
    avg_tenure = filtered_df["tenure"].mean()
    avg_salary = filtered_df["estimated_salary"].mean()

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("Average Age", f"{filtered_df['age'].mean():.1f} yrs", f"Median: {filtered_df['age'].median():.0f} yrs")
    with c2:
        render_kpi_card("Gender Split (M / F)", f"{male_pct:.1f}% / {female_pct:.1f}%", "Portfolio Mix")
    with c3:
        render_kpi_card("Average Tenure", f"{avg_tenure:.2f} yrs", "Relationship Length")
    with c4:
        render_kpi_card("Avg Estimated Salary", f"${avg_salary:,.0f}", "Annual Estimate")

    col1, col2 = st.columns(2)
    with col1:
        fig_age = px.histogram(
            filtered_df,
            x="age",
            nbins=25,
            color="churn_status",
            color_discrete_map={"Retained": COLORS["blue"], "Churned": COLORS["red"]},
            barmode="overlay",
            opacity=0.75,
            labels={"age": "Age (Years)", "churn_status": "Status"},
        )
        st.plotly_chart(style_plotly(fig_age, "Age Distribution by Churn Status"), use_container_width=True)

    with col2:
        gender_agg = (
            filtered_df.groupby("gender", as_index=False)
            .agg(
                Customers=("churn", "count"),
                Churn_Rate_Pct=("churn", lambda s: round(s.mean() * 100, 2)),
                Avg_Balance=("balance", lambda s: round(s.mean(), 2)),
            )
        )
        fig_gender = px.bar(
            gender_agg,
            x="gender",
            y="Customers",
            color="Churn_Rate_Pct",
            text="Customers",
            color_continuous_scale=[COLORS["blue"], COLORS["gold"], COLORS["red"]],
            labels={"gender": "Gender", "Churn_Rate_Pct": "Churn Rate (%)"},
        )
        fig_gender.update_traces(texttemplate="%{text:,}", textposition="outside")
        st.plotly_chart(style_plotly(fig_gender, "Gender Distribution & Churn Rate"), use_container_width=True)

    age_agg = (
        filtered_df.groupby("age_group", as_index=False)
        .agg(
            Customers=("churn", "count"),
            Avg_Balance=("balance", lambda s: round(s.mean(), 2)),
            Avg_Credit_Score=("credit_score", lambda s: round(s.mean(), 1)),
            Churn_Rate_Pct=("churn", lambda s: round(s.mean() * 100, 2)),
        )
    )
    age_agg["order"] = age_agg["age_group"].apply(lambda x: age_group_order.index(x) if x in age_group_order else 99)
    age_agg = age_agg.sort_values("order").drop(columns=["order"])

    fig_age_grp = px.bar(
        age_agg,
        x="age_group",
        y="Churn_Rate_Pct",
        text="Churn_Rate_Pct",
        color_discrete_sequence=[COLORS["red"]],
        labels={"age_group": "Age Group", "Churn_Rate_Pct": "Churn Rate (%)"},
    )
    fig_age_grp.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
    st.plotly_chart(style_plotly(fig_age_grp, "Churn Rate Across Age Groups"), use_container_width=True)

    st.dataframe(age_agg, use_container_width=True, hide_index=True)
    download_aggregated_csv(age_agg, "demographics_age_summary.csv", "Download Age Demographics Summary (CSV)")
