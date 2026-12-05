from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "clean_sales.csv"
CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_FILE)
df["order_date"] = pd.to_datetime(df["order_date"])
sns.set_theme(style="whitegrid")


# (--- Exercise 1 ---)

region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    hue="region",
    palette="viridis",
    legend=False,
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue (USD)")
plt.tight_layout()
plt.savefig(CHART_DIR / "q1_revenue_by_region.png", dpi=150)
plt.close()

top_region = region_revenue.iloc[0]
regional_average = region_revenue["revenue"].mean()
top_region_above_average = (
    (top_region["revenue"] - regional_average) / regional_average * 100
)
print(
    f"Top region: {top_region['region']} with "
    f"${top_region['revenue']:,.2f} in revenue, "
    f"{top_region_above_average:.1f}% above the regional average."
)


# (--- Exercise 2 ---)

df["month"] = df["order_date"].dt.month
monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

plt.figure(figsize=(9, 5))
plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    linewidth=2,
    color="#2878B5",
)
plt.xticks(range(1, 13), [pd.Timestamp(2025, month, 1).strftime("%b") for month in range(1, 13)])
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (USD)")
plt.tight_layout()
plt.savefig(CHART_DIR / "q2_monthly_trend.png", dpi=150)
plt.close()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_monthly_revenue = monthly_revenue.mean()
peak_percent_above_average = (
    (peak_revenue - average_monthly_revenue) / average_monthly_revenue * 100
)
peak_month_name = pd.Timestamp(2025, peak_month, 1).strftime("%B")
print(
    f"Peak month: {peak_month_name} generated ${peak_revenue:,.2f}, "
    f"{peak_percent_above_average:.1f}% above the monthly average."
)


# (--- Exercise 3 ---)

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="revenue", bins=20, color="#55A868")
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue (USD)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(CHART_DIR / "q3_order_distribution.png", dpi=150)
plt.close()

print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size: ${mean_order:,.2f}")

if mean_order > median_order * 1.02:
    skew = "right-skewed"
    analyst_note = (
        "Use the median for a typical order because a few large orders inflate "
        "the mean."
    )
elif median_order > mean_order * 1.02:
    skew = "left-skewed"
    analyst_note = (
        "Use the median for a typical order because unusually small orders pull "
        "the mean down."
    )
else:
    skew = "approximately symmetric"
    analyst_note = "The mean and median are close, so either summarizes a typical order."
print(f"The distribution is {skew}. {analyst_note}")


# (--- Exercise 4 ---)

product_revenue = (
    df.groupby("product")["revenue"]
    .sum()
    .sort_values(ascending=True)
)

plt.figure(figsize=(9, 6))
product_revenue.plot(kind="barh", color="#E07B39")
plt.title("Revenue by Product")
plt.xlabel("Revenue (USD)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(CHART_DIR / "q4_custom.png", dpi=150)
plt.close()

top_product = product_revenue.idxmax()
print(f"Top product by revenue: {top_product} (${product_revenue.max():,.2f}).")


# (--- Exercise 5 ---)

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
)
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print("\nRevenue and order count by region:")
print(region_summary)

most_orders_region = region_summary["order_count"].idxmax()
highest_aov_region = region_summary["average_order_value"].idxmax()
# South has the most orders (1,560) and the highest average order value ($400.83).
print(f"Region with the most orders: {most_orders_region}")
print(
    "Region with the highest average order value: "
    f"{highest_aov_region}"
)


# Self-assessment:
# 1. Look at each of your four charts. If someone who had never seen this
#    dataset looked at them for 10 seconds, could they state the key finding?
#    If not, what needs to change — the chart type, the labels, or the title?
#    I think the titles and labels make the main findings clear, especially
#    the region and product rankings. If a viewer missed the takeaway, I would
#    make the title more specific or highlight the leading bar or point.
# 2. The capstone requires you to state your findings as numbers with context:
#    "Region X drove $Y in revenue, which is Z% above the average." Practice
#    writing that sentence for each of your three required charts.
#    South brought in $625,298.36, about 31.0% more than the average region.
#    May was the strongest month, with $178,783.51 in revenue—11.5% above the
#    monthly average. A typical order was closer to the $189.50 median than
#    the $384.87 mean, because a few large orders pull the mean upward.
# 3. This lab is the capstone dress rehearsal. What felt difficult or unclear?
#    Note it now — the capstone is a longer version of exactly this workflow,
#    and Module 16 gives you dedicated time to finish.
#    The trickiest part was choosing a custom question that would be useful to
#    a manager and deciding how to explain the skew. For the capstone, I can
#    use the same steps and spend more time connecting each result to a clear
#    business takeaway.