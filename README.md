# CAR Inflation Forecasting

A local Streamlit application for exploring and evaluating monthly inflation forecasts for selected commodity groups in the Cordillera Administrative Region (CAR), Philippines.

The application uses preprocessed CSV datasets stored in `data/processed/`. **You do not need to run the Jupyter notebooks to use the application.** The notebooks are for data preparation, experimentation, and model development only.

## 1. What you need

Install the following on your computer:

- Python 3.11 or 3.12
- Git
- A web browser

Python 3.11 or 3.12 is recommended for compatibility with the project's scientific Python dependencies.

## 2. Download the project

Open Terminal (macOS/Linux) or Git Bash / PowerShell (Windows), then run:

```bash
git clone https://github.com/verahjd/CAR-Inflation-Forecasting.git
cd CAR-Inflation-Forecasting
```

Alternatively, download the repository as a ZIP from GitHub and extract it. Open a terminal in the extracted `CAR-Inflation-Forecasting` folder before continuing.

## 3. Check the required data files

The Streamlit application reads the prepared CSV files in `data/processed/`. At minimum, make sure these four files exist:

```text
data/
└── processed/
    ├── car_inflation_2003_2025.csv
    ├── model_evaluation_results.csv
    ├── best_model_per_commodity.csv
    └── model_predictions.csv
```

These files are required by the current `app.py`:

- `car_inflation_2003_2025.csv`: historical CPI and year-on-year inflation data, together with the external predictor columns used in the app.
- `model_evaluation_results.csv`: model evaluation metrics (MAE, RMSE, and MASE).
- `best_model_per_commodity.csv`: best-performing model summary for each commodity group.
- `model_predictions.csv`: actual and predicted values from the held-out test period.

**Important:** A GitHub clone only downloads files that have been committed and pushed to the repository. If these CSV files are not in the repository, the project owner must provide the `data/processed/` folder separately. Place the files in the exact folder shown above. The app will not work with missing files.

The app also displays the external predictor names from the historical dataset, including `Oil_Price`, `Rice_Price`, `Temperature`, and `Exchange_Rate`, when those columns are present.

## 4. Create a virtual environment

A virtual environment keeps this project's Python packages separate from other Python projects.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

If `python3` is not found, install Python 3.11 or 3.12 first, then repeat these commands.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this command in that terminal session and then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## 5. Install the dependencies

With the virtual environment activated, run:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Wait for the installation to finish. Keep the virtual environment activated while running the app.

## 6. Run the Streamlit application

From the main project folder, run:

```bash
streamlit run app.py
```

Streamlit should open the application in your default browser. If it does not, copy this address into your browser:

```text
http://localhost:8501
```

To stop the application, return to the terminal and press `Control + C`.

## 7. Application navigation

The application has five pages:

1. **Dashboard** - overview of inflation trends and model performance.
2. **Data Overview** - explore the historical inflation dataset and external predictors.
3. **Model Evaluation** - inspect MAE, RMSE, and MASE for each model and commodity group.
4. **Forecast Results** - compare actual and predicted inflation during the held-out test period.
5. **Model Comparison** - compare model performance across commodity groups and evaluation metrics.

The prediction results shown in the application are for the historical test period, **March 2021 to December 2025**. They are not forecasts beyond December 2025.

## 8. Troubleshooting

### `FileNotFoundError` for a CSV file

Check that all four required CSV files are inside `data/processed/` and that their filenames match the names listed in Section 3 exactly.

### `ModuleNotFoundError`

Make sure the virtual environment is activated, then run:

```bash
pip install -r requirements.txt
```

### `streamlit: command not found`

Activate the virtual environment and run Streamlit through Python:

```bash
python -m streamlit run app.py
```

### Port 8501 is already in use

Run the app on another port:

```bash
streamlit run app.py --server.port 8502
```

Then open `http://localhost:8502`.

## 9. Do I need to run the notebooks?

**No.** To view and use the existing forecasting application, you only need to install the dependencies, make sure the required processed CSV files are present, and run `streamlit run app.py`.

The Jupyter notebooks in `notebooks/` are not part of the normal application startup process. They are used for data inspection, external data preprocessing, and model development. Do not run them just to launch the dashboard.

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

The `data/raw/` and `notebooks/` folders are not required to launch the existing Streamlit application, provided the required processed CSV files are already available.
