
import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="CAR Inflation Forecasting",
    page_icon="📈",
    layout="wide"
)

# --------------------------------------------------
# PATHS
# --------------------------------------------------
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data" / "processed"

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
@st.cache_data
def load_data():
    print("Files in processed folder:")
    print(list(DATA_DIR.glob("*")))

    return None

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.title("CAR Inflation Forecasting")
st.sidebar.caption("Machine Learning-Based Forecasting Framework")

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

# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------
if page == "Dashboard":

    st.title("CAR Inflation Forecasting Dashboard")
    st.caption(
        "Consumer Price Index inflation forecasting for the "
        "Cordillera Administrative Region"
    )

    st.divider()

    # Latest data
    latest_date = inflation["Date"].max()
    latest_data = inflation[inflation["Date"] == latest_date]

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Latest Data",
            latest_date.strftime("%B %Y")
        )

    with col2:
        st.metric(
            "Commodity Groups",
            inflation["Commodity Description"].nunique()
        )

    with col3:
        st.metric(
            "Forecasting Models",
            evaluation["Model"].nunique()
        )

    with col4:
        st.metric(
            "Historical Observations",
            len(inflation)
        )

    st.divider()

    # INFLATION TREND
    st.subheader("Inflation Trends")

    selected_commodity = st.selectbox(
        "Select Commodity Group",
        inflation["Commodity Description"].unique()
    )

    commodity_data = inflation[
        inflation["Commodity Description"] == selected_commodity
    ]

    fig = px.line(
        commodity_data,
        x="Date",
        y="Inflation",
        title=f"Year-on-Year Inflation: {selected_commodity}",
        labels={
            "Date": "Date",
            "Inflation": "Inflation Rate (%)"
        }
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="gray"
    )

    fig.update_layout(
        hovermode="x unified",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # BEST MODEL SUMMARY
    st.subheader("Best Performing Model per Commodity Group")

    st.dataframe(
        best_models,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # MODEL PERFORMANCE
    st.subheader("Overall Model Performance")

    model_summary = (
        evaluation.groupby("Model")[["MAE", "RMSE", "MASE"]]
        .mean()
        .sort_values("MAE")
        .reset_index()
    )

    fig2 = px.bar(
        model_summary,
        x="Model",
        y="MAE",
        title="Average MAE Across Commodity Groups",
        labels={"MAE": "Mean Absolute Error"}
    )

    fig2.update_layout(template="plotly_dark")

    st.plotly_chart(fig2, use_container_width=True)

