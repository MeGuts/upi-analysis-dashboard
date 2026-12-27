
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load UPI dataset
path = r"C:\Users\VARUN CHOURASIYA\OneDrive\folder\upi_transactions_beginner.csv"

df = pd.read_csv(path)

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

df = df.dropna(subset=["date", "amount"])


# Basic transaction analysis
successful = df[df["status"] == "Success"]

print("----- UPI TRANSACTION ANALYSIS -----")

print("Total Transactions:", len(df))
print("Successful Transactions:", len(successful))

print(f"Successful Payment Amount: ₹{successful['amount'].sum():,.2f}")

print(f"Average Payment: ₹{np.mean(successful['amount']):,.2f}")

print(f"Median Payment: ₹{np.median(successful['amount']):,.2f}")


# Category-wise spending
cat_sum = successful.groupby("category")["amount"].sum().sort_values(ascending=False)

cat_sum.plot(
    kind="bar",
    figsize=(8, 4),
    title="Category-wise Spending"
)

plt.xlabel("Category")
plt.ylabel("Amount (₹)")
plt.tight_layout()
plt.show()


# Monthly transaction analysis
monthly = df.groupby(
    df["date"].dt.to_period("M")
)["transaction_id"].count()

monthly.index = monthly.index.astype(str)

monthly.plot(
    kind="line",
    marker="o",
    figsize=(8, 4),
    title="Monthly Transaction Volume"
)

plt.xlabel("Month")
plt.ylabel("Number of Transactions")
plt.grid()
plt.tight_layout()
plt.show()


# Payment status analysis
df["status"].value_counts().plot(
    kind="pie",
    autopct="%.1f%%",
    startangle=90,
    title="Payment Status Distribution"
)

plt.ylabel("")
plt.tight_layout()
plt.show()
