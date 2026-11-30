
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="CAR Inflation Forecasting System",
    layout="wide"
)

# Application title
st.title("CAR Inflation Forecasting System")

st.markdown(
    """
    A forecasting and evaluation framework for monthly commodity
    group inflation in the Cordillera Administrative Region.
    """
)

st.divider()

# Project overview
st.header("System Overview")

st.write(
    """
    This system evaluates statistical and machine learning
    forecasting models for selected commodity groups in the
    Cordillera Administrative Region. It also examines whether
    incorporating external economic and environmental predictors
    improves forecasting performance.
    """
)

# Forecasting models
st.header("Forecasting Models")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Naive Forecast", "Not yet implemented")

with col2:
    st.metric("SARIMA", "Not yet implemented")

with col3:
    st.metric("Support Vector Regression", "Not yet implemented")

with col4:
    st.metric("Random Forest Regression", "Not yet implemented")

st.divider()

# Target series
st.header("Target Commodity Groups")

commodity_groups = [
    "All Items",
    "Food and Non-Alcoholic Beverages",
    "Housing, Water, Electricity, Gas and Other Fuels",
    "Transport",
    "Restaurants and Accommodation Services"
]

for group in commodity_groups:
    st.write(f"- {group}")

st.divider()

# External predictors
st.header("External Predictors")

external_predictors = [
    "World Oil Prices",
    "Local Rice Prices",
    "Temperature",
    "Philippine Peso–US Dollar Exchange Rate"
]

for predictor in external_predictors:
    st.write(f"- {predictor}")

st.divider()

# Project status
st.caption("Research Prototype | System Under Development")
