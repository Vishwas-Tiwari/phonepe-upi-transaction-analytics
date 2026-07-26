"""
Purpose: Analyze customer age demographics.
"""
import streamlit as st
import plotly.express as px
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from services.data_service import load_transactions_data, apply_global_filters
from components.sidebar_filters import render_sidebar_filters
from components.metrics_card import render_insights_box

st.set_page_config(page_title="Customer Demographics", page_icon="👥", layout="wide")
st.title("👥 Customer Demographics")

df = load_transactions_data()
filters = render_sidebar_filters(df)
filtered_df = apply_global_filters(df, filters)

if filtered_df.empty:
    st.stop()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Sender Age Group Distribution")
    sender_age = filtered_df['sender_age_group'].value_counts().reset_index()
    sender_age.columns = ['Age Group', 'Count']
    fig1 = px.pie(sender_age, values='Count', names='Age Group', hole=0.3, title="Transactions by Sender Age")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Average Spend by Age Group")
    age_spend = filtered_df.groupby('sender_age_group')['amount_inr'].mean().reset_index()
    fig2 = px.bar(age_spend, x='sender_age_group', y='amount_inr', title="ATV (Average Transaction Value) by Age", color='amount_inr')
    st.plotly_chart(fig2, use_container_width=True)

render_insights_box("Younger demographics (18-25) might have higher frequency but lower ATV compared to older demographics (36-45). Target high-ATV segments for premium financial products.", type="info")
