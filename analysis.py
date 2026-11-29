"""Sales data cleaning + EDA.
What I do here, step by step: load -> clean -> add revenue columns -> answer business questions -> save charts.
Run: python generate_data.py && python analysis.py
"""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns, os
os.makedirs("output", exist_ok=True); sns.set_style("whitegrid")
df = pd.read_csv("data/sales_data.csv")
print("Raw shape:", df.shape)
# --- cleaning ---
df = df.drop_duplicates()
df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True, errors="coerce")
df["quantity"] = df["quantity"].fillna(df["quantity"].median())
df["customer_age"] = df["customer_age"].fillna(df["customer_age"].median())
df = df.dropna(subset=["order_date"])
df["revenue"] = df["quantity"]*df["unit_price"]*(1-df["discount_pct"]/100)
df["month"] = df["order_date"].dt.to_period("M").astype(str)
print("Clean shape:", df.shape); print(df.dtypes)
df.to_csv("data/sales_data_clean.csv", index=False)
# --- questions ---
print("\nTotal revenue: Rs.", round(df["revenue"].sum()))
print("\nRevenue by category:\n", df.groupby("category")["revenue"].sum().sort_values(ascending=False).round(2))
print("\nTop 5 products:\n", df.groupby("product")["revenue"].sum().sort_values(ascending=False).head())
print("\nRevenue by city:\n", df.groupby("city")["revenue"].sum().sort_values(ascending=False).round(2))
print("\nPayment modes:\n", df["payment_mode"].value_counts(normalize=True).mul(100).round(1))
# --- charts ---
df.groupby("month")["revenue"].sum().plot(kind="line", marker="o", figsize=(10,4), title="Monthly Revenue (2024)")
plt.tight_layout(); plt.savefig("output/monthly_revenue.png", dpi=150); plt.close()
df.groupby("category")["revenue"].sum().sort_values().plot(kind="barh", figsize=(8,4), title="Revenue by Category", color="#2a7f62")
plt.tight_layout(); plt.savefig("output/revenue_by_category.png", dpi=150); plt.close()
df.groupby("city")["revenue"].sum().sort_values(ascending=False).plot(kind="bar", figsize=(9,4), title="Revenue by City", color="#3a6ea5")
plt.tight_layout(); plt.savefig("output/revenue_by_city.png", dpi=150); plt.close()
sns.histplot(df["customer_age"], bins=20, kde=True); plt.title("Customer Age Distribution")
plt.tight_layout(); plt.savefig("output/customer_age.png", dpi=150); plt.close()
print("\nCharts saved in output/ - monthly_revenue, revenue_by_category, revenue_by_city, customer_age")
