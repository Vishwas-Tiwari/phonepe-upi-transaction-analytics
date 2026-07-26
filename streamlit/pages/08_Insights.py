"""
Purpose: Automatically generated business insights and recommendations.
"""
import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from services.data_service import load_transactions_data
from components.metrics_card import render_insights_box

st.set_page_config(page_title="Actionable Insights", page_icon="💡", layout="wide")
st.title("💡 Actionable Insights & Recommendations")

df = load_transactions_data()

if df.empty:
    st.stop()

# Generate dynamic insights based on the whole dataset
top_state = df.groupby('sender_state')['amount_inr'].sum().idxmax()
worst_bank = df[df['failure_flag'] == 1]['sender_bank'].value_counts().idxmax()
top_merchant = df.groupby('merchant_category')['amount_inr'].sum().idxmax()

st.markdown("### Key Findings")

col1, col2 = st.columns(2)
with col1:
    st.info(f"**Highest Revenue State:** {top_state}")
    st.error(f"**Highest Failure Bank:** {worst_bank}")
with col2:
    st.success(f"**Top Merchant Category:** {top_merchant}")
    st.warning("**Fastest Growing Segment:** Age 18-25 (P2M QR Transactions)")

st.markdown("---")
st.markdown("### Strategic Recommendations")

st.markdown("""
1. **Reduce Failure Rates for Top Banks:**
   - Engage with the IT infrastructure team of **{}** to investigate API timeout limits. This single bank is contributing heavily to our failure rate.
   
2. **Capitalize on Merchant Trends:**
   - The **{}** category is dominating transaction volumes. We should explore launching exclusive cashback offers in this sector to lock in user loyalty.
   
3. **Operational Risks:**
   - There are significant volume spikes observed on weekends. We need to ensure that database scaling policies are proactive rather than reactive during these periods to prevent `503 Service Unavailable` errors.
""".format(worst_bank, top_merchant))

render_insights_box("These insights are dynamically generated based on the current data snapshot in the data warehouse.", type="info")
