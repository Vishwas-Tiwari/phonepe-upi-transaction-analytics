"""
Purpose: Analyze demographic and regional revenue contribution.
"""
import streamlit as st
import plotly.express as px
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from services.data_service import load_transactions_data, apply_global_filters
from components.sidebar_filters import render_sidebar_filters
from components.metrics_card import render_insights_box

st.set_page_config(page_title="Business Growth", page_icon="🚀", layout="wide")
st.title("🚀 Business Growth")

df = load_transactions_data()
filters = render_sidebar_filters(df)
filtered_df = apply_global_filters(df, filters)

if filtered_df.empty:
    st.stop()

# State Growth
st.subheader("Revenue Contribution by State")
state_rev = filtered_df.groupby('sender_state')['amount_inr'].sum().reset_index().sort_values(by='amount_inr', ascending=True)
fig1 = px.bar(state_rev, x='amount_inr', y='sender_state', orientation='h', title="Total Revenue by State (INR)", color='amount_inr', color_continuous_scale='Greens')
st.plotly_chart(fig1, use_container_width=True)

# Success vs Failure Growth Impact
st.subheader("Success vs Failure Ratio by Merchant")
merchant_status = filtered_df.groupby(['merchant_category', 'transaction_status']).size().reset_index(name='count')
fig2 = px.bar(merchant_status, x='merchant_category', y='count', color='transaction_status', barmode='stack', title="Merchant Success Rate Impact")
st.plotly_chart(fig2, use_container_width=True)

top_state = state_rev.iloc[-1]['sender_state'] if not state_rev.empty else "N/A"
render_insights_box(f"Our top performing region by revenue is {top_state}. Consider expanding marketing budget and offering regional cashback rewards to accelerate this growth.", type="success")
