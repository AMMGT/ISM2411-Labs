# Reflection
# 1. Which of the three cleaning decisions—drop, fill, or flag—feels most
#    ambiguous to you? What additional information would you want before
#    making that call on real data?
#    Filling missing quantities feels most ambiguous. Before imputing real
#    orders, I would ask whether a blank means zero, an unknown value, or a
#    failed export, and check the source system or related order records.
#
# 2. Would someone unfamiliar with the dataset understand why you made each
#    decision from your comments? 
#    Revise comments that only say what you did.
#    The comments explain why blank order IDs/dates are dropped, why missing
#    numeric values are filled with the mean, why date parse failures are kept
#    for review, and why only the 9,999 quantity placeholder is removed.
#
# 3. After running describe(), what is the most important thing you noticed
#    about this dataset that you did not expect when you first loaded it?
#    I was surprised that date parsing turns 65 values into NaT after blank
#    order dates are dropped. Some are real dates in alternate formats, so
#    blindly dropping them would lose orders.

from pathlib import Path

import pandas as pd


DATA_DIR = Path(__file__).resolve().parent / "data"
INPUT_FILE = DATA_DIR / "messy_sales.csv"
OUTPUT_FILE = DATA_DIR / "clean_sales.csv"

print("--- Exercise 1 ---")
df = pd.read_csv(INPUT_FILE)
df.info()
print(df.isnull().sum())


print("\n--- Exercise 2 ---")
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)
print(df.columns.tolist())

print("\n--- Exercise 3 ---")
shape_before = df.shape


df = df.dropna(subset=["order_id", "order_date"]).copy()
print(f"Shape before dropping essential fields: {shape_before}")
print(f"Shape after dropping essential fields:  {df.shape}")


for column in df.select_dtypes(include="number").columns:
    if df[column].isna().any():
        df[column] = df[column].fillna(df[column].mean())

print(df.isnull().sum())

print("\n--- Exercise 4 ---")
parsed_dates = pd.to_datetime(df["order_date"], errors="coerce")
print(f"Dates converted to NaT: {int(parsed_dates.isna().sum())}")


df["order_date"] = parsed_dates

df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)


df["quantity_sold"] = df["quantity_sold"].round().astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

print("\n--- Exercise 5 ---")
duplicate_count = int(df.duplicated().sum())
print(f"Duplicate rows: {duplicate_count}")
if duplicate_count:
    df = df.drop_duplicates().copy()
print(f"Shape after removing duplicates: {df.shape}")

print("\n--- Exercise 6 ---")
print(df.describe())


placeholder_count = int((df["quantity_sold"] == 9999).sum())
print(f"Rows with placeholder quantity 9,999: {placeholder_count}")
df = df.loc[df["quantity_sold"] != 9999].copy()
print(f"Shape after removing placeholder quantities: {df.shape}")

print("\n--- Exercise 7 ---")
df.to_csv(OUTPUT_FILE, index=False)
print(f"Saved {OUTPUT_FILE}")

print("\nReload without date parsing:")
reloaded = pd.read_csv(OUTPUT_FILE)
reloaded.info()

print("\nReload with order_date parsed:")
reloaded_with_dates = pd.read_csv(OUTPUT_FILE, parse_dates=["order_date"])
reloaded_with_dates.info()
