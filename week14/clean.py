# Reflection
# 1. Filling missing quantities feels most ambiguous. Before imputing real
#    orders, I would ask whether a blank means zero, an unknown value, or a
#    failed export, and check the source system or related order records.
#
# 2. The comments explain why blank order IDs/dates are dropped, why missing
#    numeric values are filled with the mean, why date parse failures are kept
#    for review, and why only the 9,999 quantity placeholder is removed.
#
# 3. I was surprised that date parsing turns 65 values into NaT after blank
#    order dates are dropped. Some are real dates in alternate formats, so
#    blindly dropping them would lose orders.

from pathlib import Path

import pandas as pd


DATA_DIR = Path(__file__).resolve().parent / "data"
INPUT_FILE = DATA_DIR / "messy_sales.csv"
OUTPUT_FILE = DATA_DIR / "clean_sales.csv"

print("--- Exercise 1: Inspect ---")
df = pd.read_csv(INPUT_FILE)
df.info()
print(df.isnull().sum())

# Inspection found 31 missing order IDs, 25 missing order dates, 111 missing
# regions, 94 missing quantities, and 362 missing customer IDs. The date,
# currency, and identifier fields load as strings; quantities load as floats
# because they contain missing values. Dates also use mixed formats.

print("\n--- Exercise 2: Standardize column names ---")
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)
print(df.columns.tolist())

print("\n--- Exercise 3: Handle missing values ---")
shape_before = df.shape

# Orders without an ID or date cannot be reliably identified or placed in time.
df = df.dropna(subset=["order_id", "order_date"]).copy()
print(f"Shape before dropping essential fields: {shape_before}")
print(f"Shape after dropping essential fields:  {df.shape}")

# Fill missing numeric values with their column mean, as a small number of
# missing quantities should not discard otherwise usable orders.
for column in df.select_dtypes(include="number").columns:
    if df[column].isna().any():
        df[column] = df[column].fillna(df[column].mean())

print(df.isnull().sum())

print("\n--- Exercise 4: Fix types and calculate revenue ---")
parsed_dates = pd.to_datetime(df["order_date"], errors="coerce")
print(f"Dates converted to NaT: {int(parsed_dates.isna().sum())}")

# Keep these rows for now: alternate valid date formats are also coerced to
# NaT, so dropping them without review could discard real orders.
df["order_date"] = parsed_dates

df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Mean imputation can produce a fractional quantity; round because sold units
# are whole items, then convert to the required integer dtype.
df["quantity_sold"] = df["quantity_sold"].round().astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

print("\n--- Exercise 5: Check duplicates ---")
duplicate_count = int(df.duplicated().sum())
print(f"Duplicate rows: {duplicate_count}")
if duplicate_count:
    df = df.drop_duplicates().copy()
print(f"Shape after removing duplicates: {df.shape}")

print("\n--- Exercise 6: Describe and remove the placeholder ---")
print(df.describe())

# The maximum quantity of 9,999 is a known placeholder, and it inflates the
# mean quantity (about 11.6) far above the median (3). Negative revenue is
# expected for returns, so those rows are kept rather than treated as errors.
placeholder_count = int((df["quantity_sold"] == 9999).sum())
print(f"Rows with placeholder quantity 9,999: {placeholder_count}")
df = df.loc[df["quantity_sold"] != 9999].copy()
print(f"Shape after removing placeholder quantities: {df.shape}")

print("\n--- Exercise 7: Save and verify ---")
df.to_csv(OUTPUT_FILE, index=False)
print(f"Saved {OUTPUT_FILE}")

print("\nReload without date parsing:")
reloaded = pd.read_csv(OUTPUT_FILE)
reloaded.info()

print("\nReload with order_date parsed:")
reloaded_with_dates = pd.read_csv(OUTPUT_FILE, parse_dates=["order_date"])
reloaded_with_dates.info()
