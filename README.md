# CAR Inflation Forecasting

A local Streamlit application for exploring and evaluating monthly inflation forecasts for selected commodity groups in the Cordillera Administrative Region (CAR), Philippines.

> **You do not need to run the Jupyter notebooks to use the application.** The Streamlit app reads the prepared CSV files in `data/processed/`.

## Contents

- [Requirements](#requirements)
- [1. Get the project](#1-get-the-project)
- [2. Check the required data files](#2-check-the-required-data-files)
- [3. Create a virtual environment](#3-create-a-virtual-environment)
- [4. Install dependencies](#4-install-dependencies)
- [5. Run the application](#5-run-the-application)
- [6. Application pages](#6-application-pages)
- [7. Troubleshooting](#7-troubleshooting)
- [8. About the notebooks](#8-about-the-notebooks)

## Requirements

Before starting, make sure you have:

- Python 3.11 or 3.12
- Git (if cloning the repository)
- A web browser

Python 3.11 or 3.12 is recommended for compatibility with the project's dependencies.

## 1. Get the project

Open Terminal on macOS (or a terminal on Windows/Linux) and run:

```bash
git clone https://github.com/verahjd/CAR-Inflation-Forecasting.git
cd CAR-Inflation-Forecasting
```

You can also download the repository as a ZIP from GitHub and extract it. Open a terminal inside the extracted `CAR-Inflation-Forecasting` folder before continuing.

## 2. Check the required data files

The application needs these four prepared CSV files:

```text
data/
└── processed/
    ├── car_inflation_2003_2025.csv
    ├── model_evaluation_results.csv
    ├── best_model_per_commodity.csv
    └── model_predictions.csv
```

| File                           | Purpose                                                             |
| ------------------------------ | ------------------------------------------------------------------- |
| `car_inflation_2003_2025.csv`  | Historical CPI, year-on-year inflation, and external predictor data |
| `model_evaluation_results.csv` | Model evaluation metrics: MAE, RMSE, and MASE                       |
| `best_model_per_commodity.csv` | Best-performing model for each commodity group                      |
| `model_predictions.csv`        | Actual and predicted values for the held-out test period            |

**Important:** Cloning the GitHub repository only downloads files that have been committed and pushed. If the four CSV files are not included in the repository, ask the project owner to provide the `data/processed/` folder separately. Put the files in the exact folder shown above. The application cannot start without them.

The historical dataset may include these external predictor columns: `Oil_Price`, `Rice_Price`, `Temperature`, and `Exchange_Rate`.

## 3. Create a virtual environment

A virtual environment keeps this project's Python packages separate from other projects.

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, run the following command in the same terminal session, then activate the environment again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4. Install dependencies

With the virtual environment activated, run:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Wait until the installation finishes. Keep the virtual environment activated while using the application.

## 5. Run the application

Make sure your terminal is in the main project folder, where `app.py` is located. Then run:

```bash
streamlit run app.py
```

The app should open in your browser. If it does not, visit:

```text
http://localhost:8501
```

To stop the application, return to the terminal and press **Control + C**.

## 6. Application pages

The application contains five pages:

1. **Dashboard** - overview of inflation trends and model performance.
2. **Data Overview** - explore the historical inflation dataset and external predictors.
3. **Model Evaluation** - inspect MAE, RMSE, and MASE for each model and commodity group.
4. **Forecast Results** - compare actual and predicted inflation during the held-out test period.
5. **Model Comparison** - compare model performance across commodity groups and evaluation metrics.

**Evaluation period:** March 2021 to December 2025. The displayed predictions are historical test-set predictions, not forecasts beyond December 2025.

## 7. Troubleshooting

### A. `FileNotFoundError` for a CSV file

Confirm that all four required CSV files are inside `data/processed/` and that their filenames match Section 2 exactly.

### B. `ModuleNotFoundError`

Make sure the virtual environment is activated. Then reinstall the dependencies:

```bash
pip install -r requirements.txt
```

### C. `streamlit: command not found`

The virtual environment may not be activated. Activate it, then run Streamlit through Python:

```bash
python -m streamlit run app.py
```

### D. Port 8501 is already in use

Run the application on another port:

```bash
streamlit run app.py --server.port 8502
```

Then open `http://localhost:8502` in your browser.

## 8. About the notebooks

**You do not need to run any Jupyter notebooks to launch the existing application.**

The notebooks in `notebooks/` are for development tasks:

- `01_data_inspection.ipynb` - data inspection
- `02_external_data_preprocessing.ipynb` - external data preprocessing
- `03_model_development.ipynb` - model development and evaluation

For normal use, simply install the dependencies, ensure the required processed CSV files are available, and run:

```bash
streamlit run app.py
```

---

## Project structure

```text
CAR-Inflation-Forecasting/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── raw/
│   └── processed/
│       ├── car_inflation_2003_2025.csv
│       ├── model_evaluation_results.csv
│       ├── best_model_per_commodity.csv
│       └── model_predictions.csv
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_external_data_preprocessing.ipynb
│   └── 03_model_development.ipynb
└── src/
```

The `data/raw/` and `notebooks/` folders are not needed to launch the existing Streamlit application if the required processed CSV files are already available.
