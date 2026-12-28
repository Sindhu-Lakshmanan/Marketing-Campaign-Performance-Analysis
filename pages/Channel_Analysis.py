import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Channel Analysis",
    page_icon="📢",
    layout="wide"
)

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv("df_all.csv")

# ==========================================
# BLACK AND GOLD THEME
# ==========================================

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


# ==========================================
# TITLE
# ==========================================

st.title("📢 Channel Performance Analysis")

st.markdown(
    "### Marketing Channel Effectiveness Overview"
)


# ==========================================
# SPLIT CHANNELS
# ==========================================

channel_df = df.copy()

channel_df["Channel_Used"] = (
    channel_df["Channel_Used"]
    .fillna("")
    .str.split(",")
)

channel_df = channel_df.explode(
    "Channel_Used",
    ignore_index=True
)

channel_df["Channel_Used"] = (
    channel_df["Channel_Used"].str.strip()
)

channel_df = channel_df[
    channel_df["Channel_Used"] != ""
]


import numpy as np
import plotly.graph_objects as go

# Create the campaign type vs channel count table
channel_data = pd.crosstab(
    channel_df["Campaign_Type"],
    channel_df["Channel_Used"]
)

# Original values for displaying inside cells
raw_values = channel_data.values

# Log transformation only for colour intensity
log_values = np.log1p(raw_values)

# Create annotations with contrasting text colours
annotations = []

for i in range(raw_values.shape[0]):
    for j in range(raw_values.shape[1]):

        value = raw_values[i, j]

        text_color = (
            "white"
            if log_values[i, j] < log_values.max() * 0.45
            else "#121212"
        )

        annotations.append(
            dict(
                x=channel_data.columns[j],
                y=channel_data.index[i],
                text=f"{value:,}",
                showarrow=False,
                font=dict(
                    color=text_color,
                    size=13,
                    family="Arial"
                )
            )
        )

fig_heatmap = go.Figure(
    data=go.Heatmap(
        z=log_values,
        x=channel_data.columns,
        y=channel_data.index,
        colorscale=[
    [0, "#3A3A3A"],
    [0.3, "#594719"],
    [0.65, "#D4AF37"],
    [1, "#FFF0A6"]],xgap=3,ygap=3,
        customdata=raw_values,
        colorbar=dict(
            title="Log Count",
            title_font=dict(color="#D4AF37"),
            tickfont=dict(color="white")
        ),
        hovertemplate=(
            "Campaign Type: %{y}<br>"
            "Channel: %{x}<br>"
            "Actual Count: %{customdata:,}"
            "<extra></extra>"
        )
    )
)

fig_heatmap.update_layout(
    title="Channel Distribution Across Campaign Types",
    annotations=annotations,
    paper_bgcolor="#121212",
    plot_bgcolor="#121212",
    font=dict(color="white"),
    title_font=dict(color="#D4AF37", size=20),
    height=600,
    margin=dict(l=60, r=60, t=90, b=120),
    xaxis=dict(
        title="Marketing Channels",
        tickangle=-45
    ),
    yaxis=dict(
        title="Campaign Type"
    )
)

st.plotly_chart(fig_heatmap, use_container_width=True)

# ==========================================
# CHANNEL SUMMARY
# ==========================================

channel_summary = (
    channel_df.groupby("Channel_Used")
    .agg(
        Revenue=("Revenue", "mean"),
        ROI=("ROI", "mean"),
        Conversions=("Conversions", "sum"),
        Clicks=("Clicks", "sum"),
        Impressions=("Impressions", "sum"),
        Leads=("Leads", "sum"),
        Acquisition_Cost=("Acquisition_Cost", "mean")
    )
    .reset_index()
)


# ==========================================
# ADDITIONAL METRICS
# ==========================================

channel_summary["CTR (%)"] = (
    channel_summary["Clicks"] /
    channel_summary["Impressions"].replace(0, pd.NA) * 100
)

channel_summary["Conversion Rate (%)"] = (
    channel_summary["Conversions"] /
    channel_summary["Clicks"].replace(0, pd.NA) * 100
)

channel_summary["Lead Conversion Rate (%)"] = (
    channel_summary["Conversions"] /
    channel_summary["Leads"].replace(0, pd.NA) * 100
)

channel_summary["Revenue Contribution (%)"] = (
    channel_summary["Revenue"] /
    channel_summary["Revenue"].sum() * 100
)


# ==========================================
# BEST CHANNEL
# ==========================================

best_channel = channel_summary.loc[
    channel_summary["ROI"].idxmax()
]


# ==========================================
# KPI SECTION
# ==========================================

st.subheader("📊 Channel KPIs")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Total Channels",
        channel_summary["Channel_Used"].nunique()
    )

with col2:

    st.metric(
        "Highest Average ROI",
        f"{channel_summary['ROI'].max():,.2f}"
    )

with col3:

    st.metric(
        "Total Channel Conversions",
        f"{channel_summary['Conversions'].sum():,.0f}"
    )

with col4:

    st.metric(
        "Best Performing Channel",
        best_channel["Channel_Used"]
    )


st.divider()


# ==========================================
# COLOUR PALETTE
# ==========================================

gold_palette = [
    "#D4AF37",
    "#F2D58A",
    "#BDBDBD",
    "#A67C00",
    "#E5C76B",
    "#8C7853"
]


# ==========================================
# REVENUE ANALYSIS
# ==========================================

st.subheader("💰 Revenue Analysis")

col1, col2 = st.columns(2)

with col1:

    fig1 = px.bar(
        channel_summary.sort_values(
            "Revenue",
            ascending=False
        ),
        x="Channel_Used",
        y="Revenue",
        text_auto=".3s",
        title="Average Revenue by Channel",
        color="Channel_Used",
        color_discrete_sequence=gold_palette
    )

    fig1.update_layout(
        plot_bgcolor="#121212",
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )


with col2:

    fig2 = px.pie(
        channel_summary,
        names="Channel_Used",
        values="Revenue",
        title="Revenue Share of Channel Averages",
        hole=0.5,
        color_discrete_sequence=gold_palette
    )

    fig2.update_layout(
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )


# ==========================================
# ROI ANALYSIS
# ==========================================

st.subheader("📈 ROI Analysis")

fig3 = px.bar(
    channel_summary.sort_values(
        "ROI",
        ascending=False
    ),
    x="Channel_Used",
    y="ROI",
    text_auto=".2f",
    title="Average ROI by Channel",
    color="Channel_Used",
    color_discrete_sequence=gold_palette
)

fig3.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37",
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig3,
    use_container_width=True
)


# ==========================================
# ACQUISITION COST ANALYSIS
# ==========================================

st.subheader("💸 Acquisition Cost Analysis")

fig4 = px.bar(
    channel_summary.sort_values(
        "Acquisition_Cost",
        ascending=False
    ),
    x="Channel_Used",
    y="Acquisition_Cost",
    text_auto=".3s",
    title="Average Acquisition Cost by Channel",
    color="Channel_Used",
    color_discrete_sequence=gold_palette
)

fig4.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37",
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig4,
    use_container_width=True
)


# ==========================================
# ENGAGEMENT ANALYSIS
# ==========================================

st.subheader("🎯 Engagement Analysis")

col1, col2 = st.columns(2)

with col1:

    fig5 = px.bar(
        channel_summary,
        x="Channel_Used",
        y="CTR (%)",
        text_auto=".2f",
        title="Click-Through Rate by Channel",
        color="Channel_Used",
        color_discrete_sequence=gold_palette
    )

    fig5.update_layout(
        plot_bgcolor="#121212",
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )


with col2:

    fig6 = px.bar(
        channel_summary,
        x="Channel_Used",
        y="Conversion Rate (%)",
        text_auto=".2f",
        title="Click-to-Conversion Rate by Channel",
        color="Channel_Used",
        color_discrete_sequence=gold_palette
    )

    fig6.update_layout(
        plot_bgcolor="#121212",
        paper_bgcolor="#121212",
        font_color="white",
        title_font_color="#D4AF37",
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig6,
        use_container_width=True
    )


# ==========================================
# LEAD ANALYSIS
# ==========================================

st.subheader("👥 Lead Analysis")

fig7 = px.bar(
    channel_summary.sort_values(
        "Leads",
        ascending=False
    ),
    x="Channel_Used",
    y="Leads",
    text_auto=".3s",
    title="Total Leads by Channel",
    color="Channel_Used",
    color_discrete_sequence=gold_palette
)

fig7.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37",
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig7,
    use_container_width=True
)


# ==========================================
# CONVERSION ANALYSIS
# ==========================================

st.subheader("🔄 Conversion Analysis")

fig8 = px.bar(
    channel_summary.sort_values(
        "Conversions",
        ascending=False
    ),
    x="Channel_Used",
    y="Conversions",
    text_auto=".3s",
    title="Total Conversions by Channel",
    color="Channel_Used",
    color_discrete_sequence=gold_palette
)

fig8.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37",
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig8,
    use_container_width=True
)


# ==========================================
# LEAD CONVERSION RATE
# ==========================================

st.subheader("🎯 Lead-to-Conversion Analysis")

fig9 = px.bar(
    channel_summary,
    x="Channel_Used",
    y="Lead Conversion Rate (%)",
    text_auto=".2f",
    title="Lead-to-Conversion Rate by Channel",
    color="Channel_Used",
    color_discrete_sequence=gold_palette
)

fig9.update_layout(
    plot_bgcolor="#121212",
    paper_bgcolor="#121212",
    font_color="white",
    title_font_color="#D4AF37",
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig9,
    use_container_width=True
)


# ==========================================
# DETAILED SUMMARY
# ==========================================

st.subheader("📋 Channel Performance Summary")

st.dataframe(
    channel_summary.style.format({
        "Revenue": "₹{:,.2f}",
        "ROI": "{:.2f}",
        "Acquisition_Cost": "₹{:,.2f}",
        "CTR (%)": "{:.2f}%",
        "Conversion Rate (%)": "{:.2f}%",
        "Lead Conversion Rate (%)": "{:.2f}%",
        "Revenue Contribution (%)": "{:.2f}%"
    }),
    use_container_width=True
)


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <center style='color:#D4AF37;'>
        Marketing Analytics | Channel Performance Dashboard
    </center>
    """,
    unsafe_allow_html=True
)