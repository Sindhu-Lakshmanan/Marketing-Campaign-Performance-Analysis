import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Marketing Analytics",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# 2. LOAD DATASET
# --------------------------------------------------

df = pd.read_csv("df_all.csv")


# --------------------------------------------------
# 3. CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main Background */

.stApp {
    background-color: #121212;
    color: #FFFFFF;
}

.block-container {
    padding-top: 2rem;
}

/* Headings */

h1 {
    color: #D4AF37 !important;
    font-size: 36px !important;
}

h2, h3 {
    color: #F2D58A !important;
}

p, label {
    color: #FFFFFF !important;
}

/* KPI Cards */

[data-testid="stMetric"] {
    background-color: #242424;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #D4AF37;
    box-shadow: 0 4px 12px rgba(212,175,55,0.12);
}

[data-testid="stMetricLabel"] {
    color: #BDBDBD !important;
}

[data-testid="stMetricValue"] {
    color: #D4AF37 !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #1E1E1E !important;
    border-right: 2px solid #D4AF37;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

/* Sidebar Selectbox */

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #242424 !important;
    border: 1px solid #D4AF37 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #FFFFFF !important;
}

/* Dropdown Options */

[role="listbox"] {
    background-color: #242424 !important;
}

[role="option"] {
    background-color: #242424 !important;
    color: #FFFFFF !important;
}

/* Buttons */

.stButton > button {
    background-color: #D4AF37;
    color: #121212 !important;
    border-radius: 8px;
    border: none;
    height: 48px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #F2D58A;
    color: #121212 !important;
}

/* Dividers */

hr {
    border-color: #D4AF37;
}


/* KPI value size */
[data-testid="stMetricValue"] {
    color: #D4AF37 !important;
    font-size: 22px !important;
}

/* KPI label size */
[data-testid="stMetricLabel"] {
    color: #BDBDBD !important;
    font-size: 14px !important;
}
</style>
""", unsafe_allow_html=True)



# --------------------------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("🎛️ Dashboard Filters")

brands = ["All"] + sorted(
    df["Brand_name"].dropna().unique().tolist()
)

selected_brand = st.sidebar.selectbox(
    "Select Brand",
    brands
)

campaign_types = ["All"] + sorted(
    df["Campaign_Type"].dropna().unique().tolist()
)

selected_campaign = st.sidebar.selectbox(
    "Select Campaign Type",
    campaign_types
)


# --------------------------------------------------
# 5. APPLY FILTERS
# --------------------------------------------------

filtered_df = df.copy()

if selected_brand != "All":

    filtered_df = filtered_df[
        filtered_df["Brand_name"] == selected_brand
    ]

if selected_campaign != "All":

    filtered_df = filtered_df[
        filtered_df["Campaign_Type"] == selected_campaign
    ]


# --------------------------------------------------
# 6. DASHBOARD HEADER
# --------------------------------------------------

st.title("📊 Marketing Analytics Dashboard")

st.markdown("""
Explore campaign performance, customer segments, marketing channels,
brand performance and machine learning insights.
""")

st.divider()


# --------------------------------------------------
# 7. KPI CARDS
# --------------------------------------------------

st.subheader("📌 Dataset Overview")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:

    st.metric(
        "Total Campaigns",
        f"{len(filtered_df):,}"
    )

with col2:
    revenue = filtered_df["Revenue"].sum()

    st.metric(
        "Total Revenue",
        f"₹{revenue/100000:.2f} L"
    )

with col3:

    st.metric(
        "Average ROI",
        f"{filtered_df['ROI'].mean():,.2f}"
    )

with col4:

    st.metric(
        "Total Leads",
        f"{filtered_df['Leads'].sum():,.0f}"
    )

with col5:

    st.metric(
        "Total Conversions",
        f"{filtered_df['Conversions'].sum():,.0f}"
    )

st.divider()


# --------------------------------------------------
# 8. CAMPAIGN PROFITABILITY
# --------------------------------------------------

st.subheader("📈 Campaign Profitability")

profit_counts = (
    filtered_df["Profit_Loss"]
    .value_counts()
    .reindex(["Profit", "Loss"], fill_value=0)
    .reset_index()
)

profit_counts.columns = ["Status", "Count"]

col1, col2 = st.columns(2)


# DONUT CHART

with col1:

    pie_fig = px.pie(
        profit_counts,
        names="Status",
        values="Count",
        title="Profit vs Loss Distribution",
        hole=0.5,
        color="Status",
        color_discrete_map={
            "Profit": "#D4AF37",
            "Loss": "#F2D58A"
        }
    )

    pie_fig.update_traces(
        textinfo="percent+label",
        textposition="inside"
    )

    pie_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#121212",
        plot_bgcolor="#1E1E1E",
        font_color="#FFFFFF"
    )
    pie_fig.update_yaxes(autorange=True)

    st.plotly_chart(
        pie_fig,
        use_container_width=True
    )


# LOGARITHMIC BAR CHART

with col2:

    bar_fig = px.bar(
        profit_counts,
        x="Status",
        y="Count",
        color="Status",
        color_discrete_map={
            "Profit": "#D4AF37",
            "Loss": "#F2D58A"
        },
        log_y=True,
        text="Count",
        title="Profit vs Loss Campaign Count"
    )

    bar_fig.update_traces(
        textposition="outside"
    )

    bar_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#121212",
        plot_bgcolor="#1E1E1E",
        font_color="#FFFFFF",
        showlegend=False,
        yaxis_title="Campaign Count (Log Scale)",
        xaxis_title="Campaign Status"
    )

    st.plotly_chart(
        bar_fig,
        use_container_width=True
    )

st.divider()


# --------------------------------------------------
# 9. REVENUE TREND ANALYSIS
# --------------------------------------------------

st.subheader("💰 Revenue Trend Analysis")

if "Date" in filtered_df.columns:

    trend_df = filtered_df.copy()

    trend_df["Date"] = pd.to_datetime(
        trend_df["Date"],
        errors="coerce"
    )

    trend_df = trend_df.dropna(subset=["Date"])

    if not trend_df.empty:

        trend_df["Month"] = (
            trend_df["Date"].dt.to_period("M").astype(str)
        )

        monthly_revenue = (
            trend_df.groupby("Month")["Revenue"]
            .sum()
            .reset_index()
        )

        revenue_fig = px.line(
            monthly_revenue,
            x="Month",
            y="Revenue",
            markers=True,
            title="Monthly Revenue",
            color_discrete_sequence=["#D4AF37"]
        )

        revenue_fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#121212",
            plot_bgcolor="#1E1E1E",
            font_color="#FFFFFF",
            xaxis_title="Month",
            yaxis_title="Revenue"
        )
        revenue_fig.update_yaxes(autorange=True)

        st.plotly_chart(
            revenue_fig,
            use_container_width=True
        )

    else:

        st.info("No valid dates available for revenue trend analysis.")

st.divider()


# --------------------------------------------------
# 10. TOP 10 CAMPAIGNS
# --------------------------------------------------

st.subheader("🏆 Top 10 Campaigns by Revenue")

if "Campaign_ID" in filtered_df.columns:

    top_campaigns = (
        filtered_df.dropna(subset=["Campaign_ID"])
        .groupby("Campaign_ID")["Revenue"]
        .sum()
        .nlargest(10)
        .reset_index()
    )

    top_fig = px.bar(
        top_campaigns,
        x="Revenue",
        y="Campaign_ID",
        orientation="h",
        text="Revenue",
        title="Top 10 Campaigns",
        color="Revenue",
        color_continuous_scale=[
            "#A67C00",
            "#D4AF37",
            "#F2D58A"
        ]
    )

    top_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#121212",
        plot_bgcolor="#1E1E1E",
        font_color="#FFFFFF",
        yaxis={"categoryorder": "total ascending"},
        coloraxis_showscale=False
    )
    top_fig.update_yaxes(autorange=True)

    st.plotly_chart(
        top_fig,
        use_container_width=True
    )

st.divider()


# --------------------------------------------------
# 11. DASHBOARD NAVIGATION
# --------------------------------------------------

st.subheader("📂 Dashboard Sections")

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "📈 Campaign Analysis",
        use_container_width=True
    ):

        st.switch_page("pages/Campaign_Analysis.py")

    if st.button(
        "📣 Channel Analysis",
        use_container_width=True
    ):

        st.switch_page("pages/Channel_Analysis.py")

    if st.button(
        "👥 Customer Segment Analysis",
        use_container_width=True
    ):

        st.switch_page("pages/Customer_Analysis.py")


with col2:

    if st.button(
        "🏷️ Brand Analysis",
        use_container_width=True
    ):

        st.switch_page("pages/Brand_Analysis.py")

    if st.button(
        "🤖 Machine Learning Insights",
        use_container_width=True
    ):

        st.switch_page("pages/ML_Insights.py")
    if st.button(
        "💡 Business Insights",
        use_container_width=True
    ):

        st.switch_page("pages/Business_Insights.py")


st.divider()


# --------------------------------------------------
# 12. DATASET PREVIEW
# --------------------------------------------------

with st.expander("🔍 View Dataset Preview"):

    st.dataframe(
        filtered_df.head(10),
        use_container_width=True
    )


# --------------------------------------------------
# 13. FOOTER
# --------------------------------------------------

st.caption(
    "Marketing Analytics Dashboard | Data Science Project"
)