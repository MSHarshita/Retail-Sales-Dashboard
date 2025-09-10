# app.py
# ========================
# Retail Sales Analysis Dashboard with Streamlit
# Author: Your Name
# Date: 2025-09-10

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import streamlit as st
import os

st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")
st.title("📊 Retail Sales Analysis Dashboard")

# -----------------------
# 1. Create Sample Dataset if Missing
# -----------------------
if not os.path.exists("Superstore_Sales.xlsx"):
    data = {
        'Order ID': [101,102,103,104,105,106,107,108,109,110],
        'Order Date': ['2025-01-01','2025-01-05','2025-01-10','2025-01-15','2025-01-20',
                       '2025-02-01','2025-02-05','2025-02-10','2025-02-15','2025-02-20'],
        'Customer Name': ['Anvi','Yajna','Yashasvi','Harshita','Anvi','Yajna','Yashasvi','Harshita','Anvi','Yajna'],
        'Region': ['West','East','Central','South','West','East','Central','South','West','East'],
        'Category': ['Furniture','Office Supplies','Technology','Furniture','Technology','Office Supplies','Furniture','Technology','Office Supplies','Furniture'],
        'Sub-Category': ['Chair','Paper','Laptop','Table','Monitor','Pen','Desk','Printer','Notebook','Sofa'],
        'Sales': [300, 50, 1200, 450, 800, 30, 700, 600, 20, 1000],
        'Quantity': [2,5,1,3,2,10,1,1,5,2]
    }
    df_sample = pd.DataFrame(data)
    df_sample.to_excel("Superstore_Sales.xlsx", index=False)
    st.success("Sample dataset created: Superstore_Sales.xlsx")

# -----------------------
# 2. Load Data
# -----------------------
df = pd.read_excel("Superstore_Sales.xlsx")
df['Order Date'] = pd.to_datetime(df['Order Date'])

# -----------------------
# 3. Filters
# -----------------------
st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Select Regions", df['Region'].unique(), default=df['Region'].unique())
categories = st.sidebar.multiselect("Select Categories", df['Category'].unique(), default=df['Category'].unique())

filtered_df = df[(df['Region'].isin(regions)) & (df['Category'].isin(categories))]

# -----------------------
# 4. Key Metrics
# -----------------------
st.subheader("Key Metrics")
total_revenue = filtered_df['Sales'].sum()
total_orders = filtered_df.shape[0]
avg_order_value = filtered_df['Sales'].mean()

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue ($)", f"{total_revenue:,.2f}")
col2.metric("Total Orders", f"{total_orders}")
col3.metric("Average Order Value ($)", f"{avg_order_value:,.2f}")

# -----------------------
# 5. Revenue by Category
# -----------------------
st.subheader("Revenue by Category")
category_sales = filtered_df.groupby('Category')['Sales'].sum().reset_index()
fig1 = px.bar(category_sales, x='Category', y='Sales', color='Category', text='Sales')
st.plotly_chart(fig1, use_container_width=True)

# -----------------------
# 6. Top 10 Customers
# -----------------------
st.subheader("Top 10 Customers")
top_customers = filtered_df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(10)
fig2 = px.bar(top_customers.reset_index(), x='Customer Name', y='Sales', text='Sales', color='Sales', color_continuous_scale='Viridis')
st.plotly_chart(fig2, use_container_width=True)

# -----------------------
# 7. Monthly Sales Trend
# -----------------------
st.subheader("Monthly Sales Trend")
monthly_sales = filtered_df.groupby(filtered_df['Order Date'].dt.to_period('M'))['Sales'].sum()
monthly_sales.index = monthly_sales.index.to_timestamp()
fig3 = px.line(monthly_sales, x=monthly_sales.index, y='Sales', markers=True)
st.plotly_chart(fig3, use_container_width=True)

# -----------------------
# 8. Sales by Region
# -----------------------
st.subheader("Sales by Region")
region_sales = filtered_df.groupby('Region')['Sales'].sum().reset_index()
fig4 = px.pie(region_sales, names='Region', values='Sales', title='Sales by Region')
st.plotly_chart(fig4, use_container_width=True)

# -----------------------
# 9. Most Profitable Sub-Category
# -----------------------
st.subheader("Most Profitable Sub-Categories")
subcat_sales = filtered_df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False)
fig5 = px.bar(subcat_sales.reset_index(), x='Sub-Category', y='Sales', text='Sales', color='Sales', color_continuous_scale='Inferno')
st.plotly_chart(fig5, use_container_width=True)

# -----------------------
# 10. Correlation Heatmap
# -----------------------
st.subheader("Correlation Heatmap")
fig6, ax = plt.subplots(figsize=(8,5))
sns.heatmap(filtered_df.corr(), annot=True, cmap='coolwarm', ax=ax)
st.pyplot(fig6)

# -----------------------
# Done
# -----------------------
st.success("✅ Dashboard Loaded Successfully!")