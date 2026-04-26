import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

DB = 'db/ecommerce.db'

def run_query(sql):
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df

st.set_page_config(page_title="Olist Sales Dashboard", layout="wide")
st.title("Olist Sales Dashboard")
st.caption("Source: Olist Brazilian E-commerce Public Dataset")

# --- KPI row ---
col1,col2,col3 = st.columns(3)
kpi = run_query("""
    SELECT
      ROUND(SUM(p.payment_value), 2) AS revenue,
      COUNT(DISTINCT o.order_id) AS orders,
      ROUND(AVG(p.payment_value), 2) AS avg_order
    FROM orders o
    JOIN payments p ON o.order_id = p.order_id
    WHERE o.order_status = 'delivered'
""")

col1.metric("Total Revenue", f"R$ {kpi['revenue'][0]:,.0f}")
col2.metric("Delivered Orders", f"{kpi['orders'][0]:,}")
col3.metric("Avg Order Value", f"R$ {kpi['avg_order'][0]:,.2f}")

# --- Monthly Revenue Chart ---
st.subheader("Monthly Revenue (delivered orders)")
monthly = run_query("""
    SELECT strftime('%Y-%m', o.order_purchase_timestamp) AS month,
           ROUND(SUM(p.payment_value), 2) AS revenue
    FROM orders o JOIN payments p ON o.order_id = p.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY month ORDER BY month
""")
fig1 = px.line(monthly, x="month", y="revenue", markers=True)
st.plotly_chart(fig1, use_container_width=True)

# --- Category & payment side by side ---
col_a, col_b = st.columns(2)
with col_a:
    st.subheader("Top 10 categories")
    cats = run_query("""
        SELECT prod.product_category_name AS category,
               ROUND(SUM(i.price), 2) AS revenue
        FROM items i JOIN products prod ON i.product_id = prod.product_id
        GROUP BY category ORDER BY revenue DESC LIMIT 10
    """)
    fig2 = px.bar(cats, x="revenue", y="category", orientation='h')
    st.plotly_chart(fig2, use_container_width=True)

with col_b:
    st.subheader("Payment types")
    pay = run_query("""
        SELECT payment_type, ROUND(SUM(payment_value), 2) AS total
        FROM payments GROUP BY payment_type ORDER BY total DESC
    """)
    fig3 = px.pie(pay, names="payment_type", values="total")
    st.plotly_chart(fig3, use_container_width=True)

st.caption("Built with Python, SQLite, and Streamlit")