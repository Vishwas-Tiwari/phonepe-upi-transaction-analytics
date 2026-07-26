"""
Purpose: Root cause analysis of transaction failures.
"""
import streamlit as st
import plotly.express as px
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from services.data_service import load_transactions_data, apply_global_filters
from components.sidebar_filters import render_sidebar_filters
from components.metrics_card import render_insights_box

st.set_page_config(page_title="Failure Analytics", page_icon="📉", layout="wide")
st.title("📉 Failure Analytics")

df = load_transactions_data()
filters = render_sidebar_filters(df)
filtered_df = apply_global_filters(df, filters)

if filtered_df.empty:
    st.stop()

# Isolate failures
failures = filtered_df[filtered_df['failure_flag'] == 1]

if failures.empty:
    st.success("No failures found for the selected criteria!")
    st.stop()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Failures by Bank")
    bank_fails = failures['sender_bank'].value_counts().reset_index()
    bank_fails.columns = ['Bank', 'Failure Count']
    fig = px.bar(bank_fails, x='Bank', y='Failure Count', title="Bank-wise Failure Volume", color='Failure Count', color_continuous_scale='Reds')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Failures by State")
    state_fails = failures['sender_state'].value_counts().reset_index()
    state_fails.columns = ['State', 'Failure Count']
    fig2 = px.bar(state_fails, x='State', y='Failure Count', title="State-wise Failure Volume", color='Failure Count', color_continuous_scale='Reds')
    st.plotly_chart(fig2, use_container_width=True)

# Failure Trends over Time
st.subheader("Failure Trend Over Time")
fail_trend = failures.groupby('date').size().reset_index(name='count')
fig3 = px.line(fail_trend, x='date', y='count', title="Daily Failure Trend", markers=True)
st.plotly_chart(fig3, use_container_width=True)

worst_bank = bank_fails.iloc[0]['Bank'] if not bank_fails.empty else "N/A"
render_insights_box(f"The highest number of failures are originating from {worst_bank}. Investigate API latency and network timeout thresholds for this specific bank.", type="warning")
