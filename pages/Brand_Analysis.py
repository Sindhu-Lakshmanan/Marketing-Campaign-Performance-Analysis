
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Brand Analysis",
    page_icon="🏷️",
    layout="wide"
)

# Load dataset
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
}

h1, h2, h3 {
    color: #D4AF37 !important;
}

p, label {
    color: #FFFFFF;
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

# Title
st.title("🏷️ Brand Performance Analysis")
st.markdown("Compare marketing performance across Nykaa, Purplle and Tira.")

# Brand Summary
brand_summary = df.groupby("Brand_name").agg({
    "Revenue": "sum",
    "ROI": "mean",
    "Leads": "sum",
    "Conversions": "sum",
    "Acquisition_Cost": "sum",
    "Impressions": "sum",
    "Clicks": "sum"
}).reset_index()

# Additional Metrics
brand_summary["Conversion_Rate"] = (
    brand_summary["Conversions"] /
    brand_summary["Clicks"].replace(0, pd.NA) * 100
)

brand_summary["Lead_Conversion_Rate"] = (
    brand_summary["Conversions"] /
    brand_summary["Leads"].replace(0, pd.NA) * 100
)

brand_summary["Revenue_Contribution"] = (
    brand_summary["Revenue"] /
    brand_summary["Revenue"].sum() * 100
)

# Profit and Loss Summary
profit_summary = (
    df.groupby(["Brand_name", "Profit_Loss"])
    .size()
    .reset_index(name="Campaign_Count")
)

brand_profit_pct = (
    df.groupby("Brand_name")["Profit_Loss"]
    .apply(lambda x: (x == "Profit").mean() * 100)
    .reset_index(name="Profit_Percentage")
)

# KPI Cards
st.subheader("📊 Overall Brand Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Brands", brand_summary["Brand_name"].nunique())

with col2:
    st.metric("Total Revenue", f"₹{brand_summary['Revenue'].sum()/100000:.2f} L")

with col3:
    st.metric("Total Leads", f"{brand_summary['Leads'].sum():,.0f}")

with col4:
    st.metric("Total Conversions", f"{brand_summary['Conversions'].sum():,.0f}")


# Revenue by Brand
st.subheader("💰 Revenue Analysis")

fig1 = px.bar(
    brand_summary.sort_values("Revenue", ascending=False),
    x="Brand_name",
    y="Revenue",
    text_auto=".3s",
    title="Total Revenue by Brand",
    color="Brand_name",
    color_discrete_sequence=["#D4AF37", "#F2D58A", "#BDBDBD"]
)

fig1.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)
fig1.update_yaxes(autorange=True)
fig1.update_yaxes(title="Revenue (₹)", range=None)
st.plotly_chart(fig1, use_container_width=True)


# Revenue Contribution
fig2 = px.pie(
    brand_summary,
    names="Brand_name",
    values="Revenue",
    title="Revenue Contribution by Brand",
    hole=0.55,
    color_discrete_sequence=["#D4AF37", "#F2D58A", "#BDBDBD"]
)

fig2.update_layout(
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)

st.plotly_chart(fig2, use_container_width=True)
fig2.update_yaxes(autorange=True)

# ROI by Brand
st.subheader("📈 ROI Analysis")

fig3 = px.bar(
    brand_summary.sort_values("ROI", ascending=False),
    x="Brand_name",
    y="ROI",
    text_auto=".2f",
    title="Average ROI by Brand",
    color="Brand_name",
    color_discrete_sequence=["#D4AF37", "#F2D58A", "#BDBDBD"]
)

fig3.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)
fig3.update_yaxes(
    range=[6000,6200],
    autorange=False)

st.plotly_chart(fig3, use_container_width=True)


# Acquisition Cost
fig4 = px.bar(
    brand_summary.sort_values("Acquisition_Cost", ascending=False),
    x="Brand_name",
    y="Acquisition_Cost",
    title="Total Acquisition Cost by Brand",
    text_auto=".3s",
    color="Brand_name",
    color_discrete_sequence=["#D4AF37", "#F2D58A", "#BDBDBD"]
)

fig4.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)
    

st.plotly_chart(fig4, use_container_width=True)


# Conversion Analysis
st.subheader("🎯 Conversion Analysis")

col1, col2 = st.columns(2)

with col1:
    fig5 = px.bar(
        brand_summary,
        x="Brand_name",
        y="Conversion_Rate",
        title="Click-to-Conversion Rate (%)",
        text_auto=".2f",
        color="Brand_name",
        color_discrete_sequence=["#D4AF37", "#F2D58A", "#BDBDBD"]
    )

    fig5.update_layout(
        plot_bgcolor="#121212",
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37"
    )
    fig5.update_yaxes(
    range=[20,22],
    autorange=False)

    st.plotly_chart(fig5, use_container_width=True)

with col2:
    fig6 = px.bar(
        brand_summary,
        x="Brand_name",
        y="Lead_Conversion_Rate",
        title="Lead-to-Conversion Rate (%)",
        text_auto=".2f",
        color="Brand_name",
        color_discrete_sequence=["#D4AF37", "#F2D58A", "#BDBDBD"]
    )

    fig6.update_layout(
        plot_bgcolor="#121212",
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37"
    )
    fig6.update_yaxes(
    range=[52,56],
    autorange=False)

    st.plotly_chart(fig6, use_container_width=True)


# Profit vs Loss
st.subheader("💹 Profit and Loss Analysis")

fig7 = px.bar(
    profit_summary,
    x="Brand_name",
    y="Campaign_Count",
    color="Profit_Loss",
    barmode="group",
    title="Profit vs Loss Campaign Count by Brand",
    color_discrete_map={
        "Profit": "#D4AF37",
        "Loss": "#E57373"
    }
)

fig7.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)
fig7.update_yaxes(range=[55540, 55560],
    autorange=False)

st.plotly_chart(fig7, use_container_width=True)


# Profit Percentage
fig8 = px.bar(
    brand_profit_pct,
    x="Brand_name",
    y="Profit_Percentage",
    title="Profit Percentage by Brand",
    text_auto=".4f",
    color="Brand_name",
    color_discrete_sequence=["#D4AF37", "#F2D58A", "#BDBDBD"]
)

fig8.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37"
)
fig8.update_yaxes( range=[99.99,100],
    autorange=False)

fig8.update_yaxes(title="Profit Percentage (%)")
st.plotly_chart(fig8, use_container_width=True)


# Detailed Table
st.subheader("📋 Brand Performance Summary")

st.dataframe(
    brand_summary.style.format({
        "Revenue": "₹{:,.0f}",
        "ROI": "{:.2f}",
        "Acquisition_Cost": "₹{:,.0f}",
        "Conversion_Rate": "{:.2f}%",
        "Lead_Conversion_Rate": "{:.2f}%",
        "Revenue_Contribution": "{:.2f}%"
    }),
    use_container_width=True
)

# Footer
st.markdown("---")
st.markdown(
    "<center style='color:#D4AF37;'>Marketing Analytics | Brand Performance Dashboard</center>",
    unsafe_allow_html=True
)
