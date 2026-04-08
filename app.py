import streamlit as st
import pandas as pd

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Futuristic Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# ------------------ CUSTOM CSS ------------------
st.markdown("""
    <style>
    body {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #1c1f26;
        padding: 10px;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# ------------------ TITLE ------------------
st.title("🚀 Futuristic Sales Dashboard")

# ------------------ LOAD DATA ------------------
df = pd.read_csv("data/sales_data.csv")

# ------------------ SIDEBAR FILTERS ------------------
st.sidebar.header("🔍 Filters")

region = st.sidebar.selectbox("Select Region", df["Region"].unique())
category = st.sidebar.selectbox("Select Category", df["Category"].unique())

filtered_df = df[
    (df["Region"] == region) &
    (df["Category"] == category)
]

# ------------------ KPIs ------------------
col1, col2, col3 = st.columns(3)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_qty = filtered_df["Quantity"].sum()

col1.metric("💰 Total Sales", f"₹{total_sales}")
col2.metric("📈 Total Profit", f"₹{total_profit}")
col3.metric("📦 Quantity Sold", total_qty)

# ------------------ CHARTS ------------------
st.subheader("📊 Sales by Product")
st.bar_chart(filtered_df.groupby("Product")["Sales"].sum())

st.subheader("📈 Sales Trend")
st.line_chart(filtered_df.groupby("Date")["Sales"].sum())

st.subheader("🏆 Profit by Category")
st.bar_chart(df.groupby("Category")["Profit"].sum())

st.subheader("🌍 Region Performance")
st.bar_chart(df.groupby("Region")["Profit"].sum())

# ------------------ DATA TABLE ------------------
st.subheader("📋 Data Preview")
st.dataframe(filtered_df)