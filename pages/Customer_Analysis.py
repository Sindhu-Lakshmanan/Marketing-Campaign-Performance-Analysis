
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")



st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #121212;
    color: #FFFFFF;
}

/* Main headings */
h1, h2, h3 {
    color: #D4AF37 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #1E1E1E;
}

/* Sidebar headings and labels */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: #F2D58A !important;
}

/* Multiselect and date input */
[data-baseweb="select"] > div,
[data-baseweb="input"] > div {
    background-color: #242424 !important;
    color: white !important;
    border: 1px solid #D4AF37 !important;
}

/* Dropdown text */
[data-baseweb="select"] span {
    color: white !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #242424;
    padding: 18px;
    border-radius: 10px;
    border: 1px solid #D4AF37;
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #F2D58A !important;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #D4AF37;
    border-radius: 8px;
}

/* Divider */
hr {
    border-color: #D4AF37;
}

</style>
""", unsafe_allow_html=True)

df = pd.read_csv("df_all.csv")

# -----------------------------
# PAGE TITLE
# -----------------------------

st.title("👥 Customer Analysis")

# -----------------------------
# FILTER SECTION
# -----------------------------

st.sidebar.header("🔍 Filters")

# Brand Filter
brands = sorted(df['Brand_name'].dropna().unique())

selected_brands = st.sidebar.multiselect(
    "Select Brand",
    brands,
    default=brands
)

# Campaign Type Filter
campaign_types = sorted(df['Campaign_Type'].dropna().unique())

selected_campaigns = st.sidebar.multiselect(
    "Select Campaign Type",
    campaign_types,
    default=campaign_types
)

# Target Audience Filter
audiences = sorted(df['Target_Audience'].dropna().unique())

selected_audiences = st.sidebar.multiselect(
    "Select Target Audience",
    audiences,
    default=audiences
)

# Customer Segment Filter
segments = sorted(df['Customer_Segment'].dropna().unique())

selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    segments,
    default=segments
)

# Date Filter
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

valid_dates = df['Date'].dropna()

if not valid_dates.empty:
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(valid_dates.min().date(), valid_dates.max().date()),
        min_value=valid_dates.min().date(),
        max_value=valid_dates.max().date()
    )
else:
    date_range = None

# -----------------------------
# APPLY FILTERS
# -----------------------------

filtered_df = df[
    (df['Brand_name'].isin(selected_brands)) &
    (df['Campaign_Type'].isin(selected_campaigns)) &
    (df['Target_Audience'].isin(selected_audiences)) &
    (df['Customer_Segment'].isin(selected_segments))
].copy()

if date_range and len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        (filtered_df['Date'].dt.date >= start_date) &
        (filtered_df['Date'].dt.date <= end_date)
    ]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# -----------------------------
# KPI SECTION
# -----------------------------

total_revenue = filtered_df['Revenue'].sum()
total_leads = filtered_df['Leads'].sum()
total_conversions = filtered_df['Conversions'].sum()
avg_roi = filtered_df['ROI'].mean()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Revenue", f"₹{total_revenue:,.0f}")

with col2:
    st.metric("Total Leads", f"{total_leads:,.0f}")

with col3:
    st.metric("Total Conversions", f"{total_conversions:,.0f}")

with col4:
    st.metric("Average ROI", f"{avg_roi:.2f}")

st.divider()

# -----------------------------
# CUSTOMER SEGMENT SUMMARY
# -----------------------------

customer_summary = (
    filtered_df.groupby('Customer_Segment')
    .agg({
        'Revenue': 'sum',
        'Leads': 'sum',
        'Conversions': 'sum',
        'ROI': 'mean'
    })
    .reset_index()
)

# -----------------------------
# REVENUE BY SEGMENT
# -----------------------------

fig1 = px.bar(
    customer_summary,
    x='Customer_Segment',
    y='Revenue',
    title='Revenue by Customer Segment',
    text_auto='.2s'
)

st.plotly_chart(fig1, use_container_width=True)

# -----------------------------
# LEADS BY SEGMENT
# -----------------------------

fig2 = px.bar(
    customer_summary,
    x='Customer_Segment',
    y='Leads',
    title='Leads by Customer Segment',
    text_auto='.2s'
)

st.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# CONVERSIONS BY SEGMENT
# -----------------------------

fig3 = px.bar(
    customer_summary,
    x='Customer_Segment',
    y='Conversions',
    title='Conversions by Customer Segment',
    text_auto='.2s'
)

st.plotly_chart(fig3, use_container_width=True)

# -----------------------------
# ROI BY SEGMENT
# -----------------------------

fig4 = px.bar(
    customer_summary,
    x='Customer_Segment',
    y='ROI',
    title='Average ROI by Customer Segment',
    text_auto='.2f'
)

st.plotly_chart(fig4, use_container_width=True)

# -----------------------------
# CONVERSION SHARE
# -----------------------------

fig5 = px.pie(
    customer_summary,
    names='Customer_Segment',
    values='Conversions',
    title='Conversion Share by Customer Segment'
)

st.plotly_chart(fig5, use_container_width=True)

# -----------------------------
# TOP CUSTOMER SEGMENTS TABLE
# -----------------------------

st.subheader("Customer Segment Performance")

top_segments = customer_summary.sort_values(
    by='Revenue',
    ascending=False
)

st.dataframe(
    top_segments,
    use_container_width=True
)
