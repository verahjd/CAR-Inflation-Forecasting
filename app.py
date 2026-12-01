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

PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data" / "processed"


# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------
@st.cache_data
def load_data():
    inflation = pd.read_csv(DATA_DIR / "car_inflation_2003_2025.csv")
    evaluation = pd.read_csv(DATA_DIR / "model_evaluation_results.csv")
    best_models = pd.read_csv(DATA_DIR / "best_model_per_commodity.csv")
    predictions = pd.read_csv(DATA_DIR / "model_predictions.csv")

    inflation["Date"] = pd.to_datetime(inflation["Date"], errors="coerce")
    predictions["Date"] = pd.to_datetime(predictions["Date"], errors="coerce")

    return inflation, evaluation, best_models, predictions


inflation, evaluation, best_models, predictions = load_data()


# --------------------------------------------------
# COMMON HELPERS
# --------------------------------------------------
COMMODITY_COL = "Commodity Description" if "Commodity Description" in inflation.columns else "Commodity"

def metric_label(metric):
    return {
        "MAE": "Mean Absolute Error",
        "RMSE": "Root Mean Squared Error",
        "MASE": "Mean Absolute Scaled Error"
    }.get(metric, metric)

def get_prediction_columns(df):
    commodity_col = "Commodity" if "Commodity" in df.columns else "Commodity Description"
    actual_col = "Actual" if "Actual" in df.columns else "Inflation"
    predicted_col = "Predicted" if "Predicted" in df.columns else None
    model_col = "Model" if "Model" in df.columns else None
    return commodity_col, actual_col, predicted_col, model_col

def safe_download(df, filename, label="Download CSV"):
    st.download_button(
        label=label,
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=filename,
        mime="text/csv"
    )

commodities = sorted(inflation[COMMODITY_COL].dropna().unique().tolist())
models = sorted(evaluation["Model"].dropna().unique().tolist()) if "Model" in evaluation.columns else []


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.title("CAR Inflation Forecasting")
st.sidebar.caption("Machine Learning-Based Forecasting Framework")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Data Overview", "Model Evaluation", "Forecast Results", "Model Comparison"]
)


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------
if page == "Dashboard":
    st.title("CAR Inflation Forecasting Dashboard")
    st.caption("Consumer Price Index inflation forecasting for the Cordillera Administrative Region")
    st.divider()

    latest_date = inflation["Date"].max()
    latest_data = inflation[inflation["Date"] == latest_date]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Latest Data", latest_date.strftime("%B %Y"))
    col2.metric("Commodity Groups", inflation[COMMODITY_COL].nunique())
    col3.metric("Forecasting Models", evaluation["Model"].nunique())
    col4.metric("Historical Observations", f"{len(inflation):,}")

    st.divider()
    st.subheader("Inflation Trends")
    selected_commodity = st.selectbox("Select Commodity Group", commodities, key="dashboard_commodity")
    commodity_data = inflation[inflation[COMMODITY_COL] == selected_commodity]

    fig = px.line(
        commodity_data, x="Date", y="Inflation",
        title=f"Year-on-Year Inflation: {selected_commodity}",
        labels={"Date": "Date", "Inflation": "Inflation Rate (%)"}
    )
    fig.add_hline(y=0, line_dash="dash", line_color="gray")
    fig.update_layout(hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.subheader("Best Performing Model per Commodity Group")
    st.dataframe(best_models, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("Overall Model Performance")
    model_summary = (
        evaluation.groupby("Model")[["MAE", "RMSE", "MASE"]]
        .mean()
        .sort_values("MAE")
        .reset_index()
    )
    fig2 = px.bar(
        model_summary, x="Model", y="MAE",
        title="Average MAE Across Commodity Groups",
        labels={"MAE": "Mean Absolute Error"}
    )
    fig2.update_layout(xaxis_title="Model", yaxis_title="MAE")
    st.plotly_chart(fig2, use_container_width=True)


# --------------------------------------------------
# DATA OVERVIEW
# --------------------------------------------------
elif page == "Data Overview":
    st.title("Data Overview")
    st.caption("Explore the historical inflation dataset and external predictors used in the forecasting framework.")
    st.divider()

    st.subheader("Dataset Summary")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Observations", f"{len(inflation):,}")
    col2.metric("Commodity Groups", inflation[COMMODITY_COL].nunique())
    col3.metric("Start Date", inflation["Date"].min().strftime("%b %Y"))
    col4.metric("End Date", inflation["Date"].max().strftime("%b %Y"))

    st.divider()
    st.subheader("Explore Inflation Data")
    col1, col2 = st.columns([2, 1])
    with col1:
        selected_commodities = st.multiselect(
            "Commodity Groups", options=commodities, default=commodities, key="overview_commodities"
        )
    with col2:
        date_range = st.date_input(
            "Date Range",
            value=(inflation["Date"].min().date(), inflation["Date"].max().date()),
            min_value=inflation["Date"].min().date(),
            max_value=inflation["Date"].max().date(),
            key="overview_dates"
        )

    filtered_data = inflation[inflation[COMMODITY_COL].isin(selected_commodities)].copy()
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
        filtered_data = filtered_data[
            (filtered_data["Date"] >= pd.Timestamp(start_date)) &
            (filtered_data["Date"] <= pd.Timestamp(end_date))
        ]

    st.subheader("Inflation Trends")
    if not filtered_data.empty:
        fig = px.line(
            filtered_data, x="Date", y="Inflation", color=COMMODITY_COL,
            labels={"Date": "Date", "Inflation": "Inflation Rate (%)", COMMODITY_COL: "Commodity Group"}
        )
        fig.add_hline(y=0, line_dash="dash", line_color="gray")
        fig.update_layout(hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No data available for the selected filters.")

    st.divider()
    st.subheader("Historical Dataset")
    display_columns = [
        c for c in [
            "Date", COMMODITY_COL, "CPI", "Inflation",
            "Oil_Price", "Rice_Price", "Temperature", "Exchange_Rate"
        ] if c in filtered_data.columns
    ]
    st.dataframe(
        filtered_data[display_columns].sort_values("Date"),
        use_container_width=True, hide_index=True
    )
    st.caption(f"Displaying {len(filtered_data):,} observations.")
    safe_download(filtered_data[display_columns], "car_inflation_filtered.csv", "Download Filtered Dataset")

    st.divider()
    st.subheader("External Predictors")
    predictor_info = pd.DataFrame({
        "Predictor": ["World Oil Prices", "Local Rice Prices", "Temperature", "Exchange Rate"],
        "Description": [
            "International oil price movements",
            "Philippine retail rice price movements",
            "Monthly temperature observations",
            "Philippine Peso to US Dollar exchange rate"
        ],
        "Variable": ["Oil_Price", "Rice_Price", "Temperature", "Exchange_Rate"]
    })
    st.dataframe(predictor_info, use_container_width=True, hide_index=True)

    predictor_columns = [c for c in ["Oil_Price", "Rice_Price", "Temperature", "Exchange_Rate"] if c in inflation.columns]
    if predictor_columns:
        st.subheader("External Predictor Trends")
        predictor_to_plot = st.selectbox("Select Predictor", predictor_columns, key="overview_predictor")
        predictor_data = inflation.drop_duplicates(subset=["Date"])[["Date", predictor_to_plot]].dropna()
        predictor_fig = px.line(predictor_data, x="Date", y=predictor_to_plot)
        predictor_fig.update_layout(hovermode="x unified")
        st.plotly_chart(predictor_fig, use_container_width=True)


# --------------------------------------------------
# MODEL EVALUATION
# --------------------------------------------------
elif page == "Model Evaluation":
    st.title("Model Evaluation")
    st.caption("Performance of forecasting models on the chronological test dataset.")
    st.info("Evaluation period: March 2021 to December 2025. Lower error values indicate better performance.")
    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        selected_commodity = st.selectbox("Commodity Group", commodities, key="evaluation_commodity")
    with col2:
        selected_metric = st.selectbox("Metric", ["MAE", "RMSE", "MASE"], key="evaluation_metric")

    commodity_eval = evaluation[evaluation["Commodity"] == selected_commodity].copy()
    if not commodity_eval.empty:
        best_row = commodity_eval.sort_values(selected_metric).iloc[0]
        c1, c2, c3 = st.columns(3)
        c1.metric("Best Model", str(best_row["Model"]))
        c2.metric(f"Best {selected_metric}", f"{best_row[selected_metric]:.4f}")
        c3.metric("Models Compared", commodity_eval["Model"].nunique())

        fig = px.bar(
            commodity_eval.sort_values(selected_metric),
            x="Model", y=selected_metric, color="Model",
            title=f"{metric_label(selected_metric)} by Model: {selected_commodity}",
            labels={selected_metric: metric_label(selected_metric)}
        )
        fig.update_layout(showlegend=False, xaxis_title="Model")
        st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.subheader("Detailed Evaluation Results")
    st.dataframe(
        evaluation.sort_values(["Commodity", "MAE"]),
        use_container_width=True, hide_index=True
    )
    safe_download(evaluation, "model_evaluation_results.csv", "Download Evaluation Results")

    st.divider()
    st.subheader("Best Model per Commodity Group")
    st.dataframe(best_models, use_container_width=True, hide_index=True)


# --------------------------------------------------
# FORECAST RESULTS
# --------------------------------------------------
elif page == "Forecast Results":
    st.title("Forecast Results")
    st.caption("Actual versus predicted inflation during the held-out test period.")
    st.info("These are historical test-set predictions, not forecasts beyond December 2025.")
    st.divider()

    commodity_col, actual_col, predicted_col, model_col = get_prediction_columns(predictions)
    required = [commodity_col, actual_col, predicted_col, model_col, "Date"]
    if not all(c in predictions.columns for c in required):
        st.error("The predictions file does not contain the expected Date, Commodity, Actual, Predicted, and Model columns.")
    else:
        col1, col2 = st.columns(2)
        with col1:
            selected_commodity = st.selectbox("Commodity Group", commodities, key="forecast_commodity")
        with col2:
            selected_model = st.selectbox("Model", models, key="forecast_model")

        forecast_data = predictions[
            (predictions[commodity_col] == selected_commodity) &
            (predictions[model_col] == selected_model)
        ].copy().sort_values("Date")

        if not forecast_data.empty:
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=forecast_data["Date"], y=forecast_data[actual_col],
                mode="lines", name="Actual Inflation"
            ))
            fig.add_trace(go.Scatter(
                x=forecast_data["Date"], y=forecast_data[predicted_col],
                mode="lines", name="Predicted Inflation"
            ))
            fig.update_layout(
                title=f"Actual vs Predicted Inflation: {selected_commodity} ({selected_model})",
                xaxis_title="Date", yaxis_title="Inflation Rate (%)",
                hovermode="x unified"
            )
            st.plotly_chart(fig, use_container_width=True)

            error_data = forecast_data.copy()
            error_data["Error"] = error_data[predicted_col] - error_data[actual_col]
            error_data["Absolute Error"] = error_data["Error"].abs()
            m1, m2, m3 = st.columns(3)
            m1.metric("MAE", f"{error_data['Absolute Error'].mean():.4f}")
            m2.metric("RMSE", f"{np.sqrt((error_data['Error'] ** 2).mean()):.4f}")
            m3.metric("Mean Error", f"{error_data['Error'].mean():.4f}")

            st.subheader("Prediction Details")
            st.dataframe(forecast_data, use_container_width=True, hide_index=True)
            safe_download(forecast_data, "selected_model_predictions.csv", "Download Selected Predictions")
        else:
            st.warning("No prediction rows found for this selection.")

        st.divider()
        st.subheader("All Test Predictions")
        st.dataframe(predictions, use_container_width=True, hide_index=True)
        safe_download(predictions, "model_predictions.csv", "Download All Predictions")


# --------------------------------------------------
# MODEL COMPARISON
# --------------------------------------------------
elif page == "Model Comparison":
    st.title("Model Comparison")
    st.caption("Compare forecasting model performance across commodity groups and evaluation metrics.")
    st.divider()

    selected_metric = st.selectbox("Comparison Metric", ["MAE", "RMSE", "MASE"], key="comparison_metric")

    metric_summary = (
        evaluation.groupby("Model")[selected_metric]
        .mean()
        .sort_values()
        .reset_index()
    )
    fig = px.bar(
        metric_summary, x="Model", y=selected_metric, color="Model",
        title=f"Average {metric_label(selected_metric)} Across Commodity Groups",
        labels={selected_metric: metric_label(selected_metric)}
    )
    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.subheader(f"{selected_metric} by Commodity Group")
    comparison_fig = px.bar(
        evaluation, x="Commodity", y=selected_metric, color="Model",
        barmode="group",
        title=f"{metric_label(selected_metric)} Comparison by Commodity",
        labels={"Commodity": "Commodity Group", selected_metric: metric_label(selected_metric)}
    )
    st.plotly_chart(comparison_fig, use_container_width=True)

    st.divider()
    st.subheader("Model Performance Heatmap")
    pivot = evaluation.pivot(index="Commodity", columns="Model", values=selected_metric)
    heatmap = px.imshow(
        pivot, text_auto=".3f", aspect="auto",
        color_continuous_scale="RdYlGn_r",
        title=f"{selected_metric} Heatmap (Lower is Better)"
    )
    st.plotly_chart(heatmap, use_container_width=True)

    st.divider()
    st.subheader("Detailed Comparison Table")
    st.dataframe(
        evaluation.sort_values(["Commodity", selected_metric]),
        use_container_width=True, hide_index=True
    )
    safe_download(evaluation, "model_comparison.csv", "Download Comparison Data")
