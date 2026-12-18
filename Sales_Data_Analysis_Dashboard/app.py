import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(page_title="Sales Analysis Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Data Analysis and Visualization Dashboard")
st.write("Explore retail sales by category, region, product and month.")

DATA_FILE = Path(__file__).parent / "sales_data.csv"
data = pd.read_csv(DATA_FILE)
data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
data["Sales"] = pd.to_numeric(data["Sales"], errors="coerce")
data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")
data = data.dropna(subset=["Date", "Sales", "Quantity"])

st.sidebar.header("Filters")
categories = st.sidebar.multiselect("Category", sorted(data["Category"].unique()), default=sorted(data["Category"].unique()))
regions = st.sidebar.multiselect("Region", sorted(data["Region"].unique()), default=sorted(data["Region"].unique()))
filtered = data[data["Category"].isin(categories) & data["Region"].isin(regions)]

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

total_sales = filtered["Sales"].sum()
total_units = filtered["Quantity"].sum()
average_sale = filtered["Sales"].mean()

a, b, c = st.columns(3)
a.metric("Total sales", f"₹{total_sales:,.0f}")
b.metric("Units sold", f"{total_units:,.0f}")
c.metric("Average transaction sales", f"₹{average_sale:,.0f}")

st.subheader("Sales by category")
category_sales = filtered.groupby("Category")["Sales"].sum().sort_values(ascending=False)
fig1, ax1 = plt.subplots()
category_sales.plot(kind="bar", ax=ax1)
ax1.set_ylabel("Sales (₹)")
ax1.set_xlabel("Category")
ax1.set_title("Total sales by category")
st.pyplot(fig1)

st.subheader("Sales by region")
region_sales = filtered.groupby("Region")["Sales"].sum().sort_values(ascending=False)
fig2, ax2 = plt.subplots()
region_sales.plot(kind="bar", ax=ax2)
ax2.set_ylabel("Sales (₹)")
ax2.set_xlabel("Region")
ax2.set_title("Total sales by region")
st.pyplot(fig2)

st.subheader("Monthly sales trend")
monthly = filtered.set_index("Date").resample("ME")["Sales"].sum()
fig3, ax3 = plt.subplots()
monthly.plot(kind="line", marker="o", ax=ax3)
ax3.set_ylabel("Sales (₹)")
ax3.set_xlabel("Month")
ax3.set_title("Monthly sales trend")
ax3.grid(True)
st.pyplot(fig3)

st.subheader("Top products")
top_products = filtered.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(5)
st.dataframe(top_products.rename("Sales (₹)").reset_index(), use_container_width=True)

st.subheader("Cleaned data")
st.dataframe(filtered, use_container_width=True)
st.download_button("Download filtered data as CSV", filtered.to_csv(index=False).encode("utf-8"),
                   file_name="filtered_sales_data.csv", mime="text/csv")

st.caption("The included dataset is sample practice data, not actual company sales.")
