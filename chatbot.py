import pandas as pd

# ---------- LOAD EXCEL ----------
file_path = r"C:\Users\pankaj.ez.kumar\OneDrive - Accenture\Emp_Dataset.xlsx"

df = pd.read_excel(file_path)

# ---------- VERIFY ----------
print(" Excel loaded successfully!\n")

print(" Shape (rows, columns):", df.shape)
print("\n Column names:")
for col in df.columns:
    print(f"   - {col}")

print("\n First 5 rows:")
print(df.head())

print("\n  Data types:")
print(df.dtypes)

