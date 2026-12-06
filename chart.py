import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the sales data 
df = pd.read_csv("data/clean_sales.csv")

# Calculate total revenue by region
region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
)

# Sort from highest to lowest
rgion_revenue = region_revenue.sort_values(
    by="revenue", ascending=False
)
# Display results
print(region_revenue)

# Create bar chart
#Exercise 1
plt.figure(figsize=(10, 6))

sns.barplot(
    data=region_revenue,
      x="region",
     y="revenue",
    color ="steelblue"
)

plt.title("Distribution of Order Revenue")
plt.xlabel("Order revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()
#The distribution is strongly right-skewed, meaning a few unusually large orders pull the mean upward. A buisness analyst should use the median because it better represents a typical order size.
print()


#Exercise 2
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)
average_revenue = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()

percentage_above_average = (
    (peak_revenue - average_revenue) / average_revenue
    * 100
)
print("Monthly Revenue:")
print(monthly_revenue)
print(f"Peak month: {peak_month}")
print(f"Percentage above average: {percentage_above_average:.2f}%")

plt.figure(figsize=(10, 6))
plt.plot(
    range(1, 13),
    monthly_revenue.values,
    marker="o",
    color="green",
    linewidth=2
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/q2_monthly_revenue_trend.png")
# plt.show()
# The peak revenue month was december, which was 26.48% above the average monthly revenue.
print()

# Exercise 3

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()

skewness = df["revenue"].skew()
print("Exercise 3")
print(f"Median order size: ${median_order:.2f}")
print(f"Mean order size: ${mean_order:.2f}")
print(f"Skewness: {skewness:.2f}")

plt.figure(figsize=(10, 6))
plt.hist(
    df["revenue"],
      bins=20,
      color="steelblue", 
      edgecolor="black"
)
plt.title("Distribution of Order Revenue")
plt.xlabel("Order revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()
# The distribution is strongly right-skewed, meaning a few unusually large orders pull the mean upward. A business analyst should use the median because it better represents a typical order size.
print()
# Exercise 4
product_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("Top Product Categories by Revenue:")
print(product_revenue)
plt.figure(figsize=(10, 6))
plt.barh(
    product_revenue.index,
    product_revenue.values,
    color="darkgreen"
)
plt.title("Top Product Categories by Total Revenue")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")

plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("charts/q4_custom.png")
plt.close()
print()
# Create a horizontal bar chart
# A horizontal bar chart makes comparing product categories easy.
# Exercise 6
region_stats = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "nunique")
).reset_index()

region_stats["average_order_value"] = (
    region_stats["total_revenue"] / region_stats["order_count"]
)

print("\nMultiple Aggregations by Region:")
print(region_stats)

most_orders = region_stats.loc[
    region_stats["order_count"].idxmax(), "region"
]

highest_average = region_stats.loc[
    region_stats["average_order_value"].idxmax(), "region"
]

print(f"Region with the most orders: {most_orders}")
print(f"Region with highest average order value: {highest_average}")
# South has the most orders with 1,465, while North has the highest average at $454.00.
