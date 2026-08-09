"""
Purpose: Executive Dashboard showing high-level KPIs.
"""
import streamlit as st
import plotly.express as px
import pandas as pd
import sys
import os

# Ensure we can import from parent directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from services.data_service import load_transactions_data, apply_global_filters
from components.sidebar_filters import render_sidebar_filters
from components.metrics_card import render_metric, render_insights_box

st.set_page_config(page_title="Executive Dashboard", page_icon="📊", layout="wide")
st.title("📊 Executive Dashboard")

df = load_transactions_data()

if df.empty:
    st.warning("No data available.")
    st.stop()

# Filters
filters = render_sidebar_filters(df)
filtered_df = apply_global_filters(df, filters)

if filtered_df.empty:
    st.warning("No transactions match the selected filters.")
    st.stop()

# Helper for formatting large numbers
def format_short_number(num):
    if num >= 1_000_000:
        return f"{num / 1_000_000:.1f}M+"
    elif num >= 1_000:
        return f"{num / 1_000:.1f}K+"
    else:
        return f"{num:.0f}"

# KPIs
total_tx = len(filtered_df)
total_amount = filtered_df['amount_inr'].sum()
atv = filtered_df['amount_inr'].mean()
failure_rate = (filtered_df['failure_flag'].sum() / total_tx) * 100 if total_tx > 0 else 0
success_rate = 100 - failure_rate

col1, col2, col3, col4 = st.columns(4)
with col1:
    render_metric("Total Transactions", format_short_number(total_tx), delta=f"Exact: {total_tx:,.0f}")
with col2:
    render_metric("Total Volume", format_short_number(total_amount), prefix="₹", delta=f"Exact: ₹{total_amount:,.0f}")
with col3:
    render_metric("Avg Transaction Value (ATV)", format_short_number(atv), prefix="₹", delta=f"Exact: ₹{atv:,.2f}")
with col4:
    render_metric("Failure Rate", f"{failure_rate:.1f}", suffix="%", delta=f"Exact: {failure_rate:.3f}%")

st.markdown("---")

# Visualizations
col1, col2 = st.columns(2)

with col1:
    st.subheader("Daily Transaction Volume")
    daily_vol = filtered_df.groupby('date')['amount_inr'].sum().reset_index()
    fig = px.line(daily_vol, x='date', y='amount_inr', title="Daily Revenue Trend")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Transaction Status Breakdown")
    status_counts = filtered_df['transaction_status'].value_counts().reset_index()
    status_counts.columns = ['Status', 'Count']
    fig2 = px.pie(status_counts, values='Count', names='Status', hole=0.4, title="Success vs Failure")
    st.plotly_chart(fig2, use_container_width=True)

# Automated Insight
best_day = daily_vol.loc[daily_vol['amount_inr'].idxmax()]
render_insights_box(f"The highest revenue day was {best_day['date']} with ₹{best_day['amount_inr']:,.0f} processed. Ensure server scaling during these peak periods.", type="success")
