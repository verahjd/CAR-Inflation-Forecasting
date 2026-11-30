
import streamlit as st

st.set_page_config(
    page_title="CAR Inflation Forecasting System",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar navigation
st.sidebar.title("CAR Inflation Forecasting")
st.sidebar.caption("Research Forecasting System")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Data Overview",
        "Model Evaluation",
        "Forecast Results",
        "Model Comparison"
    ]
)

st.sidebar.divider()
st.sidebar.caption("System Status: Under Development")

# Dashboard
if page == "Dashboard":

    st.title("Dashboard")
    st.caption(
        "Monthly commodity group inflation forecasting "
        "in the Cordillera Administrative Region"
    )

    st.divider()

    # Overview metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Target Series", "5")
    col2.metric("Forecasting Models", "4")
    col3.metric("External Predictors", "4")
    col4.metric("Evaluation Metrics", "3")

    st.divider()

    # Research configuration
    st.subheader("Research Configuration")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Target Variables**")

        targets = [
            "All Items",
            "Food and Non-Alcoholic Beverages",
            "Housing, Water, Electricity, Gas and Other Fuels",
            "Transport",
            "Restaurants and Accommodation Services"
        ]

        for target in targets:
            st.write(f"- {target}")

    with col2:
        st.markdown("**External Predictors**")

        predictors = [
            "World Oil Prices",
            "Local Rice Prices",
            "Temperature",
            "Philippine Peso–US Dollar Exchange Rate"
        ]

        for predictor in predictors:
            st.write(f"- {predictor}")

    st.divider()

    # Model overview
    st.subheader("Forecasting Models")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Statistical Models**")

        st.write("Naive Forecast")
        st.write("Seasonal ARIMA (SARIMA)")

    with col2:
        st.markdown("**Machine Learning Models**")

        st.write("Support Vector Regression (SVR)")
        st.write("Random Forest Regression")

    st.divider()

    st.subheader("Evaluation Metrics")

    col1, col2, col3 = st.columns(3)

    col1.markdown("**Mean Absolute Error (MAE)**")
    col2.markdown("**Root Mean Squared Error (RMSE)**")
    col3.markdown("**Mean Absolute Scaled Error (MASE)**")

    st.divider()

    st.caption(
        "Research Prototype | Forecasting system under development"
    )

# Placeholder pages
elif page == "Data Overview":

    st.title("Data Overview")
    st.caption("Dataset information and descriptive analysis")

    st.info("Data loading and visualization functionality will be implemented in a later development phase.")

elif page == "Model Evaluation":

    st.title("Model Evaluation")
    st.caption("Forecast performance evaluation")

    st.info("Model training and evaluation functionality will be implemented in a later development phase.")

elif page == "Forecast Results":

    st.title("Forecast Results")
    st.caption("Actual and predicted inflation values")

    st.info("Forecast visualization functionality will be implemented in a later development phase.")

elif page == "Model Comparison":

    st.title("Model Comparison")
    st.caption("Comparative analysis of forecasting performance")

    st.info("Model comparison functionality will be implemented in a later development phase.")
