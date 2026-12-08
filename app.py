import streamlit as st
import pandas as pd

# Configure dashboard page
st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load cleaned sales data
@st.cache_data
def load_data():
    return pd.read_csv("data/cleaned_sales_data.csv")

df = load_data()
# Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    options=sorted(df["Segment"].unique()),
    default=sorted(df["Segment"].unique())
)

# Apply filters
filtered_df = df[
    (df["Region"].isin(selected_regions)) &
    (df["Category"].isin(selected_categories)) &
    (df["Segment"].isin(selected_segments))
]

# Dashboard title
st.title("📊 Retail Sales & Business Performance Dashboard")

st.markdown(
    "An interactive dashboard to analyse retail sales and business performance."
)

# Display dataset information
st.write("Total Records:", len(df))
st.write("Total Columns:", len(df.columns))
st.write("Filtered Records:", len(filtered_df))
# Calculate key business metrics
# Calculate metrics using filtered data
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()
average_discount = filtered_df["Discount"].mean()

# Display KPI cards
st.subheader("Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Quantity Sold", f"{total_quantity:,}")
col4.metric("Average Discount", f"{average_discount:.1%}")
# Sales by Category Chart
st.subheader("Sales by Category")

category_sales = filtered_df.groupby("Category")["Sales"].sum()

st.bar_chart(category_sales)
# Profit by Category Chart
st.subheader("Profit by Category")

category_profit = filtered_df.groupby("Category")["Profit"].sum()

st.bar_chart(category_profit)
# Sales by Region Chart
st.subheader("Sales by Region")

region_sales = filtered_df.groupby("Region")["Sales"].sum()

st.bar_chart(region_sales)
# Profit by Region Chart
st.subheader("Profit by Region")

region_profit = filtered_df.groupby("Region")["Profit"].sum()

st.bar_chart(region_profit)
# Sales by Customer Segment Chart
st.subheader("Sales by Customer Segment")

segment_sales = filtered_df.groupby("Segment")["Sales"].sum()

st.bar_chart(segment_sales)
# Profit by Customer Segment Chart
st.subheader("Profit by Customer Segment")

segment_profit = filtered_df.groupby("Segment")["Profit"].sum()

st.bar_chart(segment_profit)
# Sales by Sub-Category Chart
st.subheader("Sales by Sub-Category")

subcategory_sales = filtered_df.groupby("Sub-Category")["Sales"].sum()

st.bar_chart(subcategory_sales)
# Profit by Sub-Category Chart
st.subheader("Profit by Sub-Category")

subcategory_profit = filtered_df.groupby("Sub-Category")["Profit"].sum()

st.bar_chart(subcategory_profit)
# Business Insights
st.subheader("📌 Key Business Insights (Overall Dataset)")

st.markdown("""
- **Top Sales Category:** Technology generates the highest sales.
- **Top Profit Category:** Technology generates the highest profit.
- **Best Performing Region:** West leads in both sales and profit.
- **Top Customer Segment:** Consumer contributes the highest sales and profit.
- **Highest Selling Sub-Category:** Phones generates the highest sales.
- **Most Profitable Sub-Category:** Copiers generates the highest profit.
- **Loss-Making Sub-Categories:** Tables, Bookcases, and Supplies generate negative profit.
""")# Data Source
st.divider()
st.caption("Dataset: Sample Superstore | Source: GitHub (Preshita14) | Currency: USD")