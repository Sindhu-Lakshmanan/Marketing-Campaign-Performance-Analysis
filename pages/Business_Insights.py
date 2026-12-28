import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Business Insights",
    page_icon="💡",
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

.stApp {
    background-color: #121212;
    color: #FFFFFF;
}

.block-container {
    padding-top: 2rem;
}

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

[data-testid="stSidebar"] {
    background-color: #1E1E1E !important;
    border-right: 2px solid #D4AF37;
}

hr {
    border-color: #D4AF37;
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
# 6. PAGE HEADER
# --------------------------------------------------

st.title("💡 Business Insights")

st.markdown("""
Explore the important findings from marketing campaign data
and understand their business implications.

This page translates data analysis into actionable recommendations.
""")

st.divider()

if filtered_df.empty:
    st.warning("No records available for the selected filters.")
    st.stop()

# --------------------------------------------------
# 7. HELPER FUNCTION
# --------------------------------------------------

def calculate_performance(data, group_column):

    result = data.groupby(group_column).agg(
        Total_Campaigns=("Revenue", "count"),
        Total_Revenue=("Revenue", "sum"),
        Average_Revenue=("Revenue", "mean"),
        Average_ROI=("ROI", "mean"),
        Profitable_Campaigns=(
            "Profit_Loss",
            lambda x: (x == "Profit").sum()
        ),
        Loss_Campaigns=(
            "Profit_Loss",
            lambda x: (x == "Loss").sum()
        )
    )

    result["Profitability_Rate"] = (
        result["Profitable_Campaigns"] /
        result["Total_Campaigns"] * 100
    )

    return result.sort_values(
        "Profitability_Rate",
        ascending=False
    )

# --------------------------------------------------
# 8. BRAND INSIGHTS
# --------------------------------------------------

st.header("🏷️ Brand Performance Insights")

brand_analysis = calculate_performance(
    filtered_df,
    "Brand_name"
)

st.dataframe(
    brand_analysis.round(2),
    use_container_width=True
)

best_brand = brand_analysis["Profitability_Rate"].idxmax()

best_brand_rate = brand_analysis.loc[
    best_brand, "Profitability_Rate"
]

highest_revenue_brand = brand_analysis[
    "Total_Revenue"
].idxmax()

highest_roi_brand = brand_analysis[
    "Average_ROI"
].idxmax()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Highest Profitability",
    str(best_brand),
    f"{best_brand_rate:.2f}%"
)

col2.metric(
    "Highest Revenue",
    str(highest_revenue_brand)
)

col3.metric(
    "Highest Average ROI",
    str(highest_roi_brand)
)

st.markdown("### 🔍 Key Findings")

st.info(
    f"""
    **Finding:** {best_brand} has the highest campaign profitability rate
    at {best_brand_rate:.2f}% among the selected brands.

    **Business Implication:** This brand has a higher proportion of
    profitable campaigns compared with the other brands.

    **Recommendation:** Investigate the campaign strategies, channels
    and customer segments contributing to this performance before
    increasing its marketing investment.
    """
)

# --------------------------------------------------
# 9. CAMPAIGN INSIGHTS
# --------------------------------------------------

st.divider()

st.header("📈 Campaign Performance Insights")

campaign_analysis = calculate_performance(
    filtered_df,
    "Campaign_Type"
)

st.dataframe(
    campaign_analysis.round(2),
    use_container_width=True
)

best_campaign = campaign_analysis[
    "Profitability_Rate"
].idxmax()

best_campaign_rate = campaign_analysis.loc[
    best_campaign, "Profitability_Rate"
]

st.info(
    f"""
    **Finding:** {best_campaign} has the highest profitability rate
    at {best_campaign_rate:.2f}% among campaign types.

    **Business Implication:** This campaign type has a higher
    proportion of profitable campaigns.

    **Recommendation:** Examine its acquisition cost, target audience
    and revenue generation to identify the factors behind its performance.
    """
)

# --------------------------------------------------
# 10. CHANNEL INSIGHTS
# --------------------------------------------------

st.divider()

st.header("📣 Marketing Channel Insights")

channel_analysis = calculate_performance(
    filtered_df,
    "Channel_Used"
)

st.dataframe(
    channel_analysis.round(2),
    use_container_width=True
)

best_channel = channel_analysis[
    "Profitability_Rate"
].idxmax()

best_channel_rate = channel_analysis.loc[
    best_channel, "Profitability_Rate"
]

st.info(
    f"""
    **Finding:** {best_channel} has the highest profitability rate
    at {best_channel_rate:.2f}% among marketing channels.

    **Business Implication:** This channel has a higher proportion
    of profitable campaigns.

    **Recommendation:** Study the audience engagement and campaign
    costs associated with this channel before making budget decisions.
    """
)

# --------------------------------------------------
# 11. CUSTOMER SEGMENT INSIGHTS
# --------------------------------------------------

st.divider()

st.header("👥 Customer Segment Insights")

customer_analysis = calculate_performance(
    filtered_df,
    "Customer_Segment"
)

st.dataframe(
    customer_analysis.round(2),
    use_container_width=True
)

best_segment = customer_analysis[
    "Profitability_Rate"
].idxmax()

best_segment_rate = customer_analysis.loc[
    best_segment, "Profitability_Rate"
]

highest_segment_revenue = customer_analysis[
    "Total_Revenue"
].idxmax()

st.info(
    f"""
    **Finding:** {best_segment} has the highest profitability rate
    at {best_segment_rate:.2f}% among customer segments.

    **Business Implication:** Campaigns targeting this segment
    have a higher proportion of profitable outcomes.

    **Recommendation:** Analyse the preferences and response patterns
    of this segment to improve future campaign targeting.
    """
)

st.markdown(
    f"""
    **Revenue observation:** {highest_segment_revenue} contributes
    the highest total revenue among customer segments.
    """
)

# --------------------------------------------------
# 12. OVERALL BUSINESS RECOMMENDATIONS
# --------------------------------------------------

st.divider()

st.header("🎯 Overall Business Recommendations")

st.markdown("""
Based on the selected dataset and the calculated performance metrics,
the marketing team can consider the following actions:
""")

st.markdown(f"""
1. **Brand Strategy:** Study the strategies used by **{best_brand}**,
   which has the highest profitability rate.

2. **Campaign Optimization:** Analyse **{best_campaign}** campaigns
   to understand the factors contributing to profitability.

3. **Channel Optimization:** Investigate **{best_channel}** and
   identify opportunities to improve channel performance.

4. **Customer Targeting:** Study **{best_segment}** customer campaigns
   to improve audience targeting and engagement.

5. **Performance Monitoring:** Monitor revenue, ROI, acquisition cost
   and profitability together before making budget allocation decisions.
""")

st.warning("""
Note: These findings describe patterns and associations in the available
campaign data. They do not establish that a particular brand, channel
or campaign type caused higher profitability.
""")

# --------------------------------------------------
# 13. NAVIGATION
# --------------------------------------------------

st.divider()

st.subheader("📂 Dashboard Navigation")

col1, col2 = st.columns(2)

with col1:

    if st.button("🏠 Main Dashboard", use_container_width=True):
        st.switch_page("marketing_streamlit.py")

    if st.button("📈 Campaign Analysis", use_container_width=True):
        st.switch_page("pages/Campaign_Analysis.py")

    if st.button("📣 Channel Analysis", use_container_width=True):
        st.switch_page("pages/Channel_Analysis.py")

with col2:

    if st.button("🏷️ Brand Analysis", use_container_width=True):
        st.switch_page("pages/Brand_Analysis.py")

    if st.button("👥 Customer Analysis", use_container_width=True):
        st.switch_page("pages/Customer_Analysis.py")

    if st.button("🤖 ML Insights", use_container_width=True):
        st.switch_page("pages/ML_Insights.py")

st.caption("Marketing Analytics Dashboard | Business Insights")