import csv
from datetime import datetime
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"
SALES_FILE = DATA_DIR / "sales.csv"
CLEANED_FILE = DATA_DIR / "cleaned.csv"
LOG_FILE = DATA_DIR / "run_log.txt"
DATA_DIR.mkdir(exist_ok=True)

print("---Exersise 1---")

with open(SALES_FILE, "r") as f:
    print(f"Opened {SALES_FILE}.")


print("---Exersise 2---")

with open(SALES_FILE, "r", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)


print("---Exersise 3---")

with open(SALES_FILE, "r", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)
    print(header)
    for row in reader:
        print(row)


print("---Exersise 4---")

total_revenue = 0
with open(SALES_FILE, "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])
        total = price * quantity
        total_revenue += total
        print(f"{product}: {quantity} units x ${price} = ${total}")
print("---Exersise 5---")

high_value = []
rows_read = 0
with open(SALES_FILE, "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows_read += 1
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])
        total = price * quantity
        if total > 100:
            high_value.append((product, f"{price:.2f}", quantity, f"{total:.2f}"))

with open(CLEANED_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Product", "Price", "Quantity", "Total"])
    for row in high_value:
        writer.writerow(row)

print(f"Wrote {len(high_value)} of {rows_read} rows to {CLEANED_FILE}.")

print("---Exersise 6---")

dict_total = 0
with open(SALES_FILE, "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        price = float(row["price"])
        quantity = int(row["quantity"])
        total = price * quantity
        dict_total += total
        print(f"{row['product']}: {quantity} units x ${price} = ${total}")

print(f"Total revenue: ${total_revenue}")
print(f"Total revenue (DictReader): ${dict_total}")

print("---Exersise 7---")
summary = {}

with open (SALES_FILE, "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
            product = row["product"]
            total = float(row["price"]) * int(row["quantity"])
            summary[product] = summary.get(product, 0) + total
for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")

print("---Exersise 8---")

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
with open (LOG_FILE, "a", newline="", encoding="utf-8") as f:
   f.write(f"{timestamp} total revenue: ${total_revenue:.2f}\n")

entries = 0
with open(LOG_FILE, "r", newline="", encoding="utf-8") as f:
    for line in f:
        entries += 1
        print(line.strip())

print(f"Log entries so far: {entries}")

# Reflection 1: Python can repeat a CSV cleanup automatically, handle many files, and
# connect the results to other programs, while Excel makes it easier to explore data
# visually and make quick edits. For a large or recurring task, Python is more
# consistent; for hands-on charts and spreadsheet formulas, Excel is often simpler.
#
# Reflection 2: An online store could append each day's order totals and processing
# time to a run log. Append mode keeps earlier records and adds each new entry, making
# it useful for tracking activity over time without replacing the log.

# Quick note: The AI on VS code added (newline="", encoding="utf-8") and now the code only functions with it. Everything else was my own code.