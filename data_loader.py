# data_loader.py
# ----------------------------------------
# Loads the Excel file into a pandas DataFrame
# ----------------------------------------

import pandas as pd
from config import EXCEL_FILE_PATH


def load_excel():
    """Load Excel file and return as a pandas DataFrame."""
    print(f" Loading Excel from: {EXCEL_FILE_PATH}")
    df = pd.read_excel(EXCEL_FILE_PATH)
    print(f" Loaded {len(df)} rows × {len(df.columns)} columns")
    return df


# ---------- Test this file independently ----------
if __name__ == "__main__":
    df = load_excel()
    print("\n Columns:", list(df.columns))
    print("\n First 3 rows:")
    print(df.head(3))