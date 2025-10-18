import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Inventory Monitor", layout="wide")
st.title("📦 Inventory Monitor Dashboard")

df = pd.read_csv("data.csv")
df['needs_reorder'] = (df['stock'] <= df['reorder_point'])

# KPIs
total_items = len(df)
low_stock = int(df['needs_reorder'].sum())
avg_lead = df['lead_time_days'].mean()

c1,c2,c3 = st.columns(3)
c1.metric("Total Items", f"{total_items}")
c2.metric("Low-Stock Items", f"{low_stock}")
c3.metric("Avg Lead Time", f"{avg_lead:.1f} days")

# Stock levels
fig1 = px.bar(df, x='item', y='stock', color='needs_reorder', title='Stock Levels (red = reorder)')
st.plotly_chart(fig1, use_container_width=True)

# Table
st.subheader("Items & Reorder Status")
st.dataframe(df.sort_values('stock'))

st.caption("Replace data.csv with real inventory data (item, stock, reorder_point, lead_time_days).")
