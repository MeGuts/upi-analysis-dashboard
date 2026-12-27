
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


# 1. Page Settings
st.set_page_config(
    page_title="UPI Analysis Dashboard",
    page_icon="💳",
    layout="wide"
)


# 2. Load Dataset
df = pd.read_csv(r"C:\Users\VARUN CHOURASIYA\OneDrive\folder\upi_transactions_beginner.csv")

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

df = df.dropna(subset=["date", "amount"])


# 3. Dashboard Header
st.title("💳 UPI Transaction Dashboard")
st.caption("Analyze your UPI transactions and spending patterns.")

st.divider()


# 4. Sidebar Filters
st.sidebar.title("Dashboard Filters")

start_date = df["date"].min().date()
end_date = df["date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(start_date, end_date)
)

categories = ["All"] + sorted(df["category"].unique())

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

statuses = ["All"] + sorted(df["status"].unique())

selected_status = st.sidebar.selectbox(
    "Payment Status",
    statuses
)

search_id = st.sidebar.text_input("Search Transaction ID")


# 5. Apply Filters
filtered_df = df.copy()

if len(date_range) == 2:

    filtered_df = filtered_df[
        (filtered_df["date"].dt.date >= date_range[0]) &
        (filtered_df["date"].dt.date <= date_range[1])
    ]

if selected_category != "All":

    filtered_df = filtered_df[
        filtered_df["category"] == selected_category
    ]

if selected_status != "All":

    filtered_df = filtered_df[
        filtered_df["status"] == selected_status
    ]

if search_id:

    filtered_df = filtered_df[
        filtered_df["transaction_id"].str.contains(
            search_id, case=False, na=False
        )
    ]


# 6. Calculate Dashboard Metrics
successful = filtered_df[
    filtered_df["status"] == "Success"
]

total_transactions = len(filtered_df)
total_success = len(successful)

total_amount = successful["amount"].sum()

if total_transactions > 0:
    success_rate = total_success / total_transactions * 100
else:
    success_rate = 0


# 7. KPI Cards
st.subheader("Transaction Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", total_transactions)
col2.metric("Successful Payments", total_success)
col3.metric("Successful Amount", f"₹{total_amount:,.2f}")
col4.metric("Success Rate", f"{success_rate:.1f}%")


st.divider()


# 8. Category Spending and Payment Status
left, right = st.columns(2)

with left:

    st.subheader("Category-wise Spending")

    if not successful.empty:

        category_spending = successful.groupby(
            "category"
        )["amount"].sum().sort_values(ascending=False)

        st.bar_chart(category_spending)

    else:
        st.info("No successful payments found.")


with right:

    st.subheader("Payment Status")

    if not filtered_df.empty:

        status_count = filtered_df["status"].value_counts()

        fig, ax = plt.subplots(figsize=(5, 4))

        ax.pie(
            status_count.values,
            labels=status_count.index,
            autopct="%.1f%%",
            startangle=90
        )

        st.pyplot(fig)
        plt.close(fig)

    else:
        st.info("No payment data found.")


st.divider()


# 9. Monthly Transaction Trend
st.subheader("Monthly Transaction Trend")

if not filtered_df.empty:

    monthly = filtered_df.copy()

    monthly["month"] = monthly["date"].dt.to_period("M").astype(str)

    monthly_transactions = monthly.groupby(
        "month"
    )["transaction_id"].count()

    st.line_chart(monthly_transactions)

else:
    st.info("No monthly data found.")


st.divider()


# 10. Transaction Details
st.subheader("Transaction Details")

st.caption(f"Showing {len(filtered_df)} transactions.")

st.dataframe(
    filtered_df,
    hide_index=True,
    use_container_width=True
)


# 11. Download Button
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download CSV Report",
    data=csv_data,
    file_name="upi_transaction_report.csv",
    mime="text/csv"
)
