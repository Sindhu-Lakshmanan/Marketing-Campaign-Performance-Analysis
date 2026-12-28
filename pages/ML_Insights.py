import streamlit as st
import pandas as pd
import joblib

st.set_page_config(layout="wide", page_title="Marketing Prediction")


# =====================================================
# BLACK AND GOLD THEME
# =====================================================

st.markdown("""
<style>

/* =========================================
   MAIN BACKGROUND
========================================= */

.stApp {
    background-color: #121212 !important;
    color: #FFFFFF !important;
}

[data-testid="stAppViewContainer"] {
    background-color: #121212 !important;
}

/* =========================================
   HEADINGS
========================================= */

h1, h2, h3 {
    color: #D4AF37 !important;
}

/* =========================================
   GENERAL TEXT
========================================= */

p {
    color: #FFFFFF !important;
}

label {
    color: #F2D58A !important;
}

/* =========================================
   SIDEBAR
========================================= */

section[data-testid="stSidebar"] {
    background-color: #1E1E1E !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #D4AF37 !important;
}



/* =========================================
   SELECTBOX
========================================= */

[data-baseweb="select"] > div {
    background-color: #242424 !important;
    border: 1px solid #D4AF37 !important;
}

[data-baseweb="select"] span {
    color: #FFFFFF !important;
}

/* Dropdown arrow */
[data-baseweb="select"] svg {
    fill: #D4AF37 !important;
}

/* Dropdown popup */
[data-baseweb="popover"] {
    background-color: #242424 !important;
}

/* Dropdown menu */
[data-baseweb="menu"] {
    background-color: #242424 !important;
}

/* Dropdown options */
[role="listbox"] {
    background-color: #242424 !important;
}

[role="option"] {
    background-color: #242424 !important;
    color: #FFFFFF !important;
}

/* Dropdown option text */
[role="option"] * {
    color: #FFFFFF !important;
}

/* Dropdown hover */
[role="option"]:hover {
    background-color: #D4AF37 !important;
    color: #121212 !important;
}

[role="option"]:hover * {
    color: #121212 !important;
}

/* =========================================
   RADIO BUTTONS
========================================= */

[data-testid="stRadio"] label {
    color: #FFFFFF !important;
}

[data-testid="stRadio"] p {
    color: #FFFFFF !important;
}

/* =========================================
   BUTTONS
========================================= */

.stButton > button {
    background-color: #D4AF37 !important;
    color: #121212 !important;
    border: 1px solid #D4AF37 !important;
    border-radius: 8px !important;
    font-weight: bold !important;
    padding: 8px 22px !important;
}

/* Button text */
.stButton > button p,
.stButton > button span,
.stButton > button div {
    color: #121212 !important;
}

/* Button hover */
.stButton > button:hover {
    background-color: #F2D58A !important;
    border: 1px solid #F2D58A !important;
    color: #121212 !important;
}

/* Button text on hover */
.stButton > button:hover p,
.stButton > button:hover span {
    color: #121212 !important;
}

/* Button focus */
.stButton > button:focus {
    background-color: #D4AF37 !important;
    color: #121212 !important;
    box-shadow: 0 0 0 2px #F2D58A !important;
}

/* =========================================
   METRICS
========================================= */

[data-testid="stMetric"] {
    background-color: #242424 !important;
    padding: 20px;
    border-radius: 10px;
    border: 1px solid #D4AF37;
}

[data-testid="stMetricLabel"] {
    color: #F2D58A !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

/* =========================================
   SUCCESS AND ERROR MESSAGES
========================================= */

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* =========================================
   DIVIDER
========================================= */

hr {
    border-color: #D4AF37 !important;
}
/* Number input box */
[data-testid="stNumberInput"] div[data-baseweb="input"] {
    background-color: #242424 !important;
    border: 2px solid #D4AF37 !important;
    border-radius: 6px !important;
}

/* Entered numbers */
[data-testid="stNumberInput"] input {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    background-color: #242424 !important;
    opacity: 1 !important;
    font-size: 16px !important;
}

/* Number input plus and minus buttons */
[data-testid="stNumberInput"] button {
    background-color: #D4AF37 !important;
    color: #121212 !important;
    border: none !important;
}

/* Plus and minus icons */
[data-testid="stNumberInput"] button svg {
    fill: #121212 !important;
    stroke: #121212 !important;
    color: #121212 !important;
}

/* Button hover */
[data-testid="stNumberInput"] button:hover {
    background-color: #F2D58A !important;
}

/* Input box focus */
[data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within {
    border: 2px solid #F2D58A !important;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# PAGE TITLE
# =====================================================

st.title("📊 Marketing Campaign Prediction")

st.markdown(
    "Predict campaign revenue and profitability using machine learning."
)

st.divider()


# =====================================================
# SELECT PREDICTION TYPE
# =====================================================

prediction_type = st.radio(
    "Select Prediction",
    ["Revenue Prediction", "Profit/Loss Prediction"],
    horizontal=True,
    key="prediction_type"
)


# =====================================================
# REVENUE PREDICTION
# =====================================================

if prediction_type == "Revenue Prediction":

    st.subheader("💰 Revenue Prediction")

    revenue_model = joblib.load("roi_model.pkl")
    X = pd.read_csv("X.csv")

    st.markdown("### Campaign Performance Details")

    col1, col2 = st.columns(2)

    with col1:

        duration = st.number_input(
            "Duration",
            min_value=1,
            key="revenue_duration"
        )

        impressions = st.number_input(
            "Impressions",
            min_value=0,
            key="revenue_impressions"
        )

        clicks = st.number_input(
            "Clicks",
            min_value=0,
            key="revenue_clicks"
        )

        leads = st.number_input(
            "Leads",
            min_value=0,
            key="revenue_leads"
        )

        conversions = st.number_input(
            "Conversions",
            min_value=0,
            key="revenue_conversions"
        )

    with col2:

        acquisition_cost = st.number_input(
            "Acquisition Cost",
            min_value=0.0,
            key="revenue_acquisition_cost"
        )

        engagement_score = st.number_input(
            "Engagement Score",
            min_value=0.0,
            key="revenue_engagement_score"
        )

        roi = st.number_input(
            "ROI",
            min_value=0.0,
            key="revenue_roi"
        )

    st.markdown("### Campaign Information")

    col3, col4 = st.columns(2)

    with col3:

        channel = st.selectbox(
            "Channel Used",
            [
                "Email",
                "Facebook",
                "Google",
                "Instagram",
                "WhatsApp",
                "YouTube"
            ],
            key="revenue_channel"
        )

        campaign_type = st.selectbox(
            "Campaign Type",
            [
                "Influencer",
                "Paid Ads",
                "SEO",
                "Social Media"
            ],
            key="revenue_campaign_type"
        )

        target_audience = st.selectbox(
            "Target Audience",
            [
                "Premium Shoppers",
                "Tier 2 City Customers",
                "Working Women",
                "Youth"
            ],
            key="revenue_target_audience"
        )

    with col4:

        language = st.selectbox(
            "Language",
            [
                "English",
                "Hindi",
                "Tamil"
            ],
            key="revenue_language"
        )

        customer_segment = st.selectbox(
            "Customer Segment",
            [
                "Premium Shoppers",
                "Tier 2 City Customers",
                "Working Women",
                "Youth"
            ],
            key="revenue_customer_segment"
        )

    st.divider()

    if st.button("Predict Revenue", key="predict_revenue"):

        input_data = pd.DataFrame(
            0,
            index=[0],
            columns=X.columns
        )

        input_data.loc[0, "Duration"] = duration
        input_data.loc[0, "Impressions"] = impressions
        input_data.loc[0, "Clicks"] = clicks
        input_data.loc[0, "Leads"] = leads
        input_data.loc[0, "Conversions"] = conversions
        input_data.loc[0, "Acquisition_Cost"] = acquisition_cost
        input_data.loc[0, "Engagement_Score"] = engagement_score
        input_data.loc[0, "ROI"] = roi

        input_data.loc[0, channel] = 1

        input_data.loc[
            0, f"Campaign_Type_{campaign_type}"
        ] = 1

        input_data.loc[
            0, f"Target_Audience_{target_audience}"
        ] = 1

        input_data.loc[
            0, f"Language_{language}"
        ] = 1

        input_data.loc[
            0, f"Customer_Segment_{customer_segment}"
        ] = 1

        revenue_pred = revenue_model.predict(input_data)[0]

        st.success("Prediction Completed")

        st.metric(
            "Predicted Revenue",
            f"₹{revenue_pred:,.2f}"
        )


# =====================================================
# PROFIT / LOSS PREDICTION
# =====================================================

elif prediction_type == "Profit/Loss Prediction":

    st.subheader("📈 Profit / Loss Prediction")

    profit_model = joblib.load("profit_model.pkl")
    X = pd.read_csv("profit_loss_X.csv")

    st.markdown("### Campaign Performance Details")

    col1, col2 = st.columns(2)

    with col1:

        duration = st.number_input(
            "Duration",
            min_value=1,
            value=1,
            key="profit_duration"
        )

        impressions = st.number_input(
            "Impressions",
            min_value=0,
            value=0,
            key="profit_impressions"
        )

        clicks = st.number_input(
            "Clicks",
            min_value=0,
            value=0,
            key="profit_clicks"
        )

        leads = st.number_input(
            "Leads",
            min_value=0,
            value=0,
            key="profit_leads"
        )

        conversions = st.number_input(
            "Conversions",
            min_value=0,
            value=0,
            key="profit_conversions"
        )

    with col2:

       
        engagement_score = st.number_input(
            "Engagement Score",
            min_value=0.0,
            value=0.0,
            key="profit_engagement_score"
        )

    st.markdown("### Campaign Information")

    col3, col4 = st.columns(2)

    with col3:

        channel = st.selectbox(
            "Channel Used",
            [
                "Email",
                "Facebook",
                "Google",
                "Instagram",
                "WhatsApp",
                "YouTube"
            ],
            key="profit_channel"
        )

        campaign_type = st.selectbox(
            "Campaign Type",
            [
                "Influencer",
                "Paid Ads",
                "SEO",
                "Social Media"
            ],
            key="profit_campaign_type"
        )

        target_audience = st.selectbox(
            "Target Audience",
            [
                "Premium Shoppers",
                "Tier 2 City Customers",
                "Working Women",
                "Youth"
            ],
            key="profit_target_audience"
        )

    with col4:

        language = st.selectbox(
            "Language",
            [
                "English",
                "Hindi",
                "Tamil"
            ],
            key="profit_language"
        )

        customer_segment = st.selectbox(
            "Customer Segment",
            [
                "Premium Shoppers",
                "Tier 2 City Customers",
                "Working Women",
                "Youth"
            ],
            key="profit_customer_segment"
        )

    st.divider()

    if st.button(
        "Predict Profit / Loss",
        key="predict_profit_loss"
    ):

        input_data = pd.DataFrame(
            0,
            index=[0],
            columns=X.columns
        )

        input_data.loc[0, "Duration"] = duration
        input_data.loc[0, "Impressions"] = impressions
        input_data.loc[0, "Clicks"] = clicks
        input_data.loc[0, "Leads"] = leads
        input_data.loc[0, "Conversions"] = conversions
        
        input_data.loc[0, "Engagement_Score"] = engagement_score

        input_data.loc[0, channel] = 1

        input_data.loc[
            0, f"Campaign_Type_{campaign_type}"
        ] = 1

        input_data.loc[
            0, f"Target_Audience_{target_audience}"
        ] = 1

        input_data.loc[
            0, f"Language_{language}"
        ] = 1

        input_data.loc[
            0, f"Customer_Segment_{customer_segment}"
        ] = 1

        prediction = profit_model.predict(input_data)[0]

        if prediction == "Profit":

            st.success(
                "The campaign is predicted to generate PROFIT."
            )

        else:

            st.error(
                "The campaign is predicted to result in LOSS."
            )