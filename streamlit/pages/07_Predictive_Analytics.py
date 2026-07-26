"""
Purpose: Predictive analytics interface for flagging high-risk transactions.
"""
import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from components.metrics_card import render_insights_box

st.set_page_config(page_title="Predictive Analytics", page_icon="🤖", layout="wide")
st.title("🤖 Predictive Analytics (Machine Learning)")

st.warning("⚠️ **System Status:** The Fraud Prediction Model (XGBoost) is currently in the training phase and is not yet deployed to this environment.")

st.markdown("""
### Future Implementation Plan
This page serves as the future home for our real-time fraud prediction engine.

Once the Machine Learning pipeline is integrated, this module will feature:
1. **Real-time Prediction Interface**: Input transaction parameters (amount, bank, time, device) to get a live probability score of failure or fraud.
2. **Feature Importance (SHAP Values)**: Understand exactly *why* a transaction was flagged as high-risk (e.g., 'Amount > 5000' + 'Nighttime' + 'Specific Bank').
3. **Model Evaluation Metrics**:
    - **Confusion Matrix**: Tracking True Positives (caught frauds) vs False Positives (declined legitimate transactions).
    - **ROC Curve**: Evaluating the threshold trade-off between risk and user experience.

### Expected Business Value
By predicting high-risk transactions *before* they hit the network, we can route them through secondary secure gateways or prompt the user for additional authentication (e.g., OTP), drastically reducing the absolute failure rate while protecting the ecosystem from fraud.
""")

render_insights_box("Data Science Team is currently working on tuning the class imbalance for the `fraud_flag` column using SMOTE before final deployment.", type="info")
