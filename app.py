import streamlit as st
import plotly.express as px
from src.clean import load_and_clean
from src import analyze

st.set_page_config(page_title="Sales Dashboard", layout="wide", page_icon="🛒")
st.title("🛒 Sales Data Analysis Dashboard")

# Load data
uploaded = st.sidebar.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"])
if uploaded:
    df = load_and_clean(uploaded)
else:
    df = load_and_clean("data/sales_data.csv")

# Sidebar filters
st.sidebar.header("Filters")
region = st.sidebar.multiselect("Region", df['Region'].unique(), default=df['Region'].unique())
category = st.sidebar.multiselect("Category", df['Category'].unique(), default=df['Category'].unique())
df = df[df['Region'].isin(region) & df['Category'].isin(category)]

# KPIs
st.subheader("📌 Key Metrics")
kpi = analyze.kpis(df)
cols = st.columns(len(kpi))
for col, (k, v) in zip(cols, kpi.items()):
    col.metric(k, v)

st.markdown("---")

# Charts row 1
col1, col2 = st.columns(2)
with col1:
    st.subheader("Revenue by Category")
    fig = px.bar(analyze.revenue_by_category(df).reset_index(),
                 x='Category', y='Net_Revenue', color='Category')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Revenue by Region")
    fig = px.pie(analyze.revenue_by_region(df).reset_index(),
                 names='Region', values='Net_Revenue')
    st.plotly_chart(fig, use_container_width=True)

# Charts row 2
col3, col4 = st.columns(2)
with col3:
    st.subheader("Monthly Revenue Trend")
    monthly = analyze.monthly_trend(df).reset_index()
    monthly['Order_Date'] = monthly['Order_Date'].astype(str)
    fig = px.line(monthly, x='Order_Date', y='Net_Revenue', markers=True)
    st.plotly_chart(fig, use_container_width=True)

with col4:
    st.subheader("Top 10 Products")
    fig = px.bar(analyze.top_products(df).reset_index(),
                 x='Net_Revenue', y='Product', orientation='h', color='Net_Revenue')
    st.plotly_chart(fig, use_container_width=True)

# Top Sales Reps
st.subheader("🏆 Top Sales Reps")
fig = px.bar(analyze.top_sales_reps(df).reset_index(),
             x='Sales_Rep', y='Net_Revenue', color='Net_Revenue',
             color_continuous_scale='Blues')
st.plotly_chart(fig, use_container_width=True)

# Raw data toggle
if st.checkbox("Show Raw Data"):
    st.dataframe(df, use_container_width=True)