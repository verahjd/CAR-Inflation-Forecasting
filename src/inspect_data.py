from pathlib import Path
import pandas as pd

# Project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Files to inspect
FILES = [
    "cpi_2018_base_backcasted_2002_2017.csv",
    "cpi_2018_base_raw.csv",
    "exchange_rate_raw.csv",
    "psa_rice_prices_2018_2025_raw.csv",
    "temperature_nasa_power_raw.csv",
    "world_bank_oil_prices_raw.xlsx",
]


def load_file(file_path):
    """Load a CSV or Excel file."""
    if file_path.suffix.lower() == ".csv":
        try:
            return pd.read_csv(file_path)
        except UnicodeDecodeError:
            return pd.read_csv(file_path, encoding="latin1")

    elif file_path.suffix.lower() in [".xlsx", ".xls"]:
        return pd.read_excel(file_path)

    else:
        raise ValueError(f"Unsupported file format: {file_path.suffix}")


def inspect_file(file_name):
    """Print basic information about a dataset."""
    file_path = RAW_DATA_DIR / file_name

    print("\n" + "=" * 80)
    print(f"FILE: {file_name}")
    print("=" * 80)

    try:
        df = load_file(file_path)

        print(f"\nDimensions: {df.shape[0]:,} rows × {df.shape[1]:,} columns")

        print("\nColumn names:")
        for column in df.columns:
            print(f"- {column}")

        print("\nFirst 5 rows:")
        print(df.head().to_string())

        print("\nData types:")
        print(df.dtypes.to_string())

        print("\nMissing values:")
        missing = df.isnull().sum()
        missing = missing[missing > 0]

        if missing.empty:
            print("No missing values detected.")
        else:
            print(missing.to_string())

        print("\n" + "-" * 80)

    except Exception as error:
        print(f"ERROR inspecting file: {error}")


def main():
    for file_name in FILES:
        inspect_file(file_name)


if __name__ == "__main__":
    main()