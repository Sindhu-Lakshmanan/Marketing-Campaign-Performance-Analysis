
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Campaign Analysis",
    page_icon="📈",
    layout="wide"
)

# Load Data
df = pd.read_csv("df_all.csv")

# Black and Gold Theme
st.markdown("""
<style>
.stApp {
    background-color: #121212;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background-color: #1E1E1E;
    border-right: 1px solid #D4AF37;
}

h1, h2, h3 {
    color: #D4AF37 !important;
}

p, label {
    color: #FFFFFF !important;
}

[data-testid="stMetric"] {
    background-color: #242424;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #D4AF37;
}

[data-testid="stMetricLabel"] {
    color: #BDBDBD !important;
}

[data-testid="stMetricValue"] {
    color: #D4AF37 !important;
}

</style>
""", unsafe_allow_html=True)

# Page Title
st.title("📈 Campaign Analysis")
st.markdown("### Campaign Performance Overview")

# Campaign Summary
campaign_summary = (
    df.groupby("Campaign_Type")
    .agg(
        Revenue=("Revenue", "sum"),
        ROI=("ROI", "mean"),
        Leads=("Leads", "sum"),
        Conversions=("Conversions", "sum"),
        Acquisition_Cost=("Acquisition_Cost", "sum"),
        Impressions=("Impressions", "sum"),
        Clicks=("Clicks", "sum")
    )
    .reset_index()
)

# Additional Metrics
campaign_summary["CTR"] = (
    campaign_summary["Clicks"] /
    campaign_summary["Impressions"].replace(0, pd.NA) * 100
)

campaign_summary["Conversion_Rate"] = (
    campaign_summary["Conversions"] /
    campaign_summary["Clicks"].replace(0, pd.NA) * 100
)

campaign_summary["Lead_Conversion_Rate"] = (
    campaign_summary["Conversions"] /
    campaign_summary["Leads"].replace(0, pd.NA) * 100
)

campaign_summary["Revenue_Contribution"] = (
    campaign_summary["Revenue"] /
    campaign_summary["Revenue"].sum() * 100
)

# KPI Section
st.subheader("📊 Overall Campaign Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Campaign Types", df["Campaign_Type"].nunique())

with col2:
    st.metric("Total Revenue", f"₹{df['Revenue'].sum()/100000:.2f} L")

with col3:
    st.metric("Average ROI", f"{df['ROI'].mean():,.2f}")

with col4:
    st.metric("Total Conversions", f"{df['Conversions'].sum():,.0f}")

st.divider()

# Colour Palette
gold_palette = ["#D4AF37", "#F2D58A", "#BDBDBD", "#A67C00"]

# Revenue Analysis
st.subheader("💰 Revenue Analysis")

col1, col2 = st.columns(2)

with col1:
    fig1 = px.bar(
        campaign_summary.sort_values("Revenue", ascending=False),
        x="Campaign_Type",
        y="Revenue",
        text_auto=".2s",
        title="Revenue by Campaign Type",
        color="Campaign_Type",
        color_discrete_sequence=gold_palette
    )

    fig1.update_layout(
        plot_bgcolor="#121212",
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37"
    )

    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.pie(
        campaign_summary,
        names="Campaign_Type",
        values="Revenue",
        title="Revenue Contribution by Campaign",
        hole=0.5,
        color_discrete_sequence=gold_palette
    )

    fig2.update_layout(
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37"
    )

    st.plotly_chart(fig2, use_container_width=True)

# ROI Analysis
st.subheader("📊 ROI Analysis")

fig3 = px.bar(
    campaign_summary.sort_values("ROI", ascending=False),
    x="Campaign_Type",
    y="ROI",
    text_auto=".2f",
    title="Average ROI by Campaign Type",
    color="Campaign_Type",
    color_discrete_sequence=gold_palette
)

fig3.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)

st.plotly_chart(fig3, use_container_width=True)

# Acquisition Cost
st.subheader("💸 Acquisition Cost Analysis")

fig4 = px.bar(
    campaign_summary.sort_values("Acquisition_Cost", ascending=False),
    x="Campaign_Type",
    y="Acquisition_Cost",
    text_auto=".2s",
    title="Acquisition Cost by Campaign Type",
    color="Campaign_Type",
    color_discrete_sequence=gold_palette
)

fig4.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)

st.plotly_chart(fig4, use_container_width=True)

# Engagement and Conversion Analysis
st.subheader("🎯 Engagement and Conversion Analysis")

col1, col2 = st.columns(2)

with col1:
    fig5 = px.bar(
        campaign_summary,
        x="Campaign_Type",
        y="CTR",
        text_auto=".2f",
        title="Click-Through Rate (CTR)",
        color="Campaign_Type",
        color_discrete_sequence=gold_palette
    )

    fig5.update_layout(
        plot_bgcolor="#121212",
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37"
    )

    st.plotly_chart(fig5, use_container_width=True)

with col2:
    fig6 = px.bar(
        campaign_summary,
        x="Campaign_Type",
        y="Conversion_Rate",
        text_auto=".2f",
        title="Click-to-Conversion Rate",
        color="Campaign_Type",
        color_discrete_sequence=gold_palette
    )

    fig6.update_layout(
        plot_bgcolor="#121212",
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37"
    )

    st.plotly_chart(fig6, use_container_width=True)

# Lead Conversion Analysis
fig7 = px.bar(
    campaign_summary,
    x="Campaign_Type",
    y="Lead_Conversion_Rate",
    text_auto=".2f",
    title="Lead-to-Conversion Rate",
    color="Campaign_Type",
    color_discrete_sequence=gold_palette
)

fig7.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)

st.plotly_chart(fig7, use_container_width=True)

# Profit and Loss Analysis
st.subheader("💹 Profit and Loss Analysis")

profit_summary = (
    df.groupby(["Campaign_Type", "Profit_Loss"])
    .size()
    .reset_index(name="Campaign_Count")
)

fig8 = px.bar(
    profit_summary,
    x="Campaign_Type",
    y="Campaign_Count",
    color="Profit_Loss",
    barmode="group",
    title="Profit vs Loss by Campaign Type",
    color_discrete_map={
        "Profit": "#D4AF37",
        "Loss": "#E57373"
    }
)

fig8.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)

st.plotly_chart(fig8, use_container_width=True)

# Leads and Conversions
st.subheader("👥 Leads and Conversions")

leads_conversions = campaign_summary.melt(
    id_vars="Campaign_Type",
    value_vars=["Leads", "Conversions"],
    var_name="Metric",
    value_name="Count"
)

fig9 = px.bar(
    leads_conversions,
    x="Campaign_Type",
    y="Count",
    color="Metric",
    barmode="group",
    title="Leads vs Conversions by Campaign Type",
    color_discrete_map={
        "Leads": "#D4AF37",
        "Conversions": "#F2D58A"
    }
)

fig9.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)

st.plotly_chart(fig9, use_container_width=True)

# Summary Table
st.subheader("📋 Campaign Performance Summary")

st.dataframe(
    campaign_summary.style.format({
        "Revenue": "₹{:,.0f}",
        "ROI": "{:.2f}",
        "Acquisition_Cost": "₹{:,.0f}",
        "CTR": "{:.2f}%",
        "Conversion_Rate": "{:.2f}%",
        "Lead_Conversion_Rate": "{:.2f}%",
        "Revenue_Contribution": "{:.2f}%"
    }),
    use_container_width=True
)

# Footer
st.markdown("---")
st.markdown(
    "<center style='color:#D4AF37;'>Marketing Analytics | Campaign Performance Dashboard</center>",
    unsafe_allow_html=True
)
