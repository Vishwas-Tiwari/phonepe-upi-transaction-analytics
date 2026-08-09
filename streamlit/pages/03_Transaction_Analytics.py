"""
Purpose: In-depth analysis of transaction volumes, amounts, and categorical trends.
"""
import streamlit as st
import plotly.express as px
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from services.data_service import load_transactions_data, apply_global_filters
from components.sidebar_filters import render_sidebar_filters
from components.metrics_card import render_insights_box

st.set_page_config(page_title="Transaction Analytics", page_icon="💸", layout="wide")
st.title("💸 Transaction Analytics")

df = load_transactions_data()
filters = render_sidebar_filters(df)
filtered_df = apply_global_filters(df, filters)

if filtered_df.empty:
    st.stop()

tab1, tab2, tab3 = st.tabs(["Hourly & Temporal Trends", "Merchant Categories", "Transaction Types"])

with tab1:
    st.subheader("Hourly Transaction Trend")
    hourly = filtered_df.groupby('hour').size().reset_index(name='count')
    fig = px.bar(hourly, x='hour', y='count', title="Volume by Hour of Day")
    st.plotly_chart(fig, use_container_width=True)
    
    peak_hour = hourly.loc[hourly['count'].idxmax()]['hour']
    render_insights_box(f"Peak transaction volume occurs at {peak_hour}:00 hours. Network optimization should be prioritized during this window.")

with tab2:
    st.subheader("Merchant Category Analysis")
    # Group by merchant category and calculate both total revenue and total transaction count
    merch = filtered_df.groupby('merchant_category').agg(
        amount_inr=('amount_inr', 'sum'),
        tx_count=('merchant_category', 'size')
    ).reset_index().sort_values(by='amount_inr', ascending=False)
    
    fig2 = px.treemap(
        merch, 
        path=['merchant_category'], 
        values='amount_inr', 
        custom_data=['tx_count'],
        title="Revenue by Merchant Category"
    )
    # Format the text to show Category, Revenue, and Transaction Count
    fig2.update_traces(texttemplate="<b>%{label}</b><br>₹%{value:,.0f}<br>Count: %{customdata[0]:,.0f}")
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    st.subheader("Transaction Type Distribution")
    ttype = filtered_df.groupby('transaction_type')['amount_inr'].sum().reset_index()
    fig3 = px.bar(ttype, x='transaction_type', y='amount_inr', title="Revenue by Transaction Type", color='transaction_type')
    st.plotly_chart(fig3, use_container_width=True)
