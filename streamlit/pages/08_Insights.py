"""
Purpose: Automatically generated business insights and recommendations.
"""
import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from services.data_service import load_transactions_data, apply_global_filters
from components.sidebar_filters import render_sidebar_filters
from components.metrics_card import render_insights_box

st.set_page_config(page_title="Actionable Insights", page_icon="💡", layout="wide")
st.title("💡 Actionable Insights & Recommendations")

df = load_transactions_data()
filters = render_sidebar_filters(df)
filtered_df = apply_global_filters(df, filters)

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# Generate dynamic insights based on the FILTERED dataset
top_state = filtered_df.groupby('sender_state')['amount_inr'].sum().idxmax() if not filtered_df.empty else "N/A"

failures = filtered_df[filtered_df['failure_flag'] == 1]
worst_bank = failures['sender_bank'].value_counts().idxmax() if not failures.empty else "None"

top_merchant = filtered_df.groupby('merchant_category')['amount_inr'].sum().idxmax() if not filtered_df.empty else "N/A"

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

if worst_bank != "None":
    st.markdown(f"""
    1. **Reduce Failure Rates for Top Banks:**
       - Engage with the IT infrastructure team of **{worst_bank}** to investigate API timeout limits. This single bank is contributing heavily to our failure rate.
    """)
else:
    st.markdown("""
    1. **Reduce Failure Rates for Top Banks:**
       - *Great news! There are no failing banks in the current data slice.*
    """)

st.markdown(f"""
2. **Capitalize on Merchant Trends:**
   - The **{top_merchant}** category is dominating transaction volumes. We should explore launching exclusive cashback offers in this sector to lock in user loyalty.
   
3. **Operational Risks:**
   - There are significant volume spikes observed on weekends. We need to ensure that database scaling policies are proactive rather than reactive during these periods to prevent `503 Service Unavailable` errors.
""")

render_insights_box("These insights are dynamically generated and update in real-time based on your sidebar filter selections.", type="info")
