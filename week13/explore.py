
# Reflection
# 1. Without looking at your code, can you explain what a boolean filter does
#    in plain English?
#    A boolean filter keeps only the rows where a condition is true, such as
#    rows whose region is South.
#
# 2. What is the difference between df["revenue"] and df[["revenue"]]? When
#    does the distinction matter?
#    df["revenue"] returns a Series (one-dimensional); df[["revenue"]] returns
#    a DataFrame (two-dimensional). This matters when an operation expects a
#    particular shape or when I want to keep a column in tabular form.
#
# 3. If a colleague who only knows Excel asked why you would choose pandas for
#    this task, what is the single most compelling reason?
#    Pandas makes repeated analysis of many rows fast and consistent. I can
#    run the same filtering and calculations again without doing them manually.
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
SALES_FILE = DATA_DIR / "retail_sales.csv"
EXPLORED_FILE = DATA_DIR / "explored.csv"

df = pd.read_csv(SALES_FILE)


print("--- Exercise 1 ---")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


print("--- Exercise 2 ---")

south = df[df["region"] == "South"]
print(len(south))
print(south.head())


print("--- Exercise 3 ---")

top_five = df.sort_values("revenue", ascending=False).head(5)
print(top_five)


print("--- Exercise 4 ---")

big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())


print("--- Exercise 5 ---")

df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())


print("--- Exercise 6 ---")

print(df["region"].unique())
print(df["region"].value_counts())


print("--- Exercise 7 ---")

selected = df[["region", "product", "revenue"]]
print(selected.shape)


print("--- Exercise 8 ---")

df.to_csv(EXPLORED_FILE, index=False)
print(f"Saved {EXPLORED_FILE}: {EXPLORED_FILE.exists()}")