import numpy as np
import pandas as pd
import streamlit as st
import os
import psycopg2
import plotly.express as px
import google.generativeai as genai
from dotenv import load_dotenv

st.set_page_config(
    page_title="Retail Intelligence Dashboard",
    layout="wide"
)

 
load_dotenv(r"C:\Users\USER\Desktop\Retail_analytics\.env")

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

 
@st.cache_data
def load_data(query):
    conn = psycopg2.connect(
        host="localhost",
        database="Retail_analytic",
        user="postgres",
        password="12345678"
    )
    df = pd.read_sql(query, conn)
    conn.close()
    return df

 
executive_summary = load_data("SELECT * FROM executive_summary;")
product_profitability = load_data("SELECT * FROM product_profitability;")
inventory_risk = load_data("SELECT * FROM inventory_risk;")
branch_performance = load_data("SELECT * FROM branch_performance;")

 
st.title("Retail Intelligence AI Platform")
st.caption("PostgreSQL + Gemini AI Insights")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Revenue", f"KES {executive_summary.total_revenue[0]:,.0f}")
col2.metric("Total Profit", f"KES {executive_summary.total_profit[0]:,.0f}")
col3.metric("Total Branches", executive_summary.total_branches[0])
col4.metric("Total Products", executive_summary.total_products[0])
col5.metric(
    "Profit Margin",
    f"{executive_summary.overall_profit_margin[0] * 100:.1f}%"
)

st.divider()
 
st.subheader("Product Profitability")
top_products = product_profitability.sort_values(
    "total_profit", ascending=False
).head(10)

fig_products = px.bar(
    top_products,
    x="product_name",
    y="total_profit",
    color="category",
    title="Top 10 Products by Profit"
)

st.plotly_chart(fig_products, use_container_width=True)

st.subheader("Branch Performance")
fig_branches = px.bar(
    branch_performance.sort_values("total_profit", ascending=False),
    x="branch_name",
    y="total_profit",
    color="region",
    title="Profit by Branch"
)

st.plotly_chart(fig_branches, use_container_width=True)

st.subheader("Inventory Risk Analysis")
st.dataframe(
    inventory_risk[
        ["branch_name", "product_name", "days_remaining", "stock_status"]
    ].sort_values("days_remaining"),
    use_container_width=True
)

st.divider()

 
st.subheader("AI-Powered Executive Insight")

def generate_insights():
    prompt = f"""
You are a senior retail data analyst.

Business summary:
- Total revenue: {executive_summary.total_revenue[0]}
- Total profit: {executive_summary.total_profit[0]}
- Profit margin: {executive_summary.overall_profit_margin[0] * 100:.1f}%

Top products by profit:
{top_products[['product_name', 'total_profit']].to_string(index=False)}

Inventory risks:
{inventory_risk[['product_name', 'stock_status']].head(10).to_string(index=False)}

Give:
1. Executive summary
2. Key risks
3. Clear recommendations
"""

    response = model.generate_content(prompt)
    return response.text

if st.button("Generate AI Insight"):
    with st.spinner("Analyzing retail performance..."):
        insight = generate_insights()
        st.success(insight)

 
st.subheader("Revenue Forecast")

forecast_prompt = f"""
Based on:
- Revenue: {executive_summary.total_revenue[0]}
- Profit margin: {executive_summary.overall_profit_margin[0] * 100:.1f}%

Predict next month's revenue trend,
highlight risks and opportunities.
"""

if st.button("Generate Forecast"):
    response = model.generate_content(forecast_prompt)
    st.info(response.text)
