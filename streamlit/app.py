"""
Purpose: Main entry point for the PhonePe Streamlit Analytics Application.
Handles page configuration, routing (if using st.navigation or traditional pages), and global state.
"""
import streamlit as st

# Configure the main page
st.set_page_config(
    page_title="PhonePe Analytics Portal",
    page_icon="💸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for PhonePe branding (Purple/Green)
st.markdown("""
<style>
    .stApp {
        background-color: #F8F9FA;
    }
    .css-1d391kg {
        background-color: #5E21AC; /* PhonePe Purple */
        color: white;
    }
    .css-1v3fvcr {
        color: white;
    }
    h1, h2, h3 {
        color: #5E21AC;
    }
    /* Simple branding in the sidebar */
    [data-testid="stSidebarNav"]::before {
        content: "PhonePe Internal Analytics";
        font-weight: bold;
        font-size: 20px;
        color: white;
        display: block;
        padding: 20px;
    }
</style>
""", unsafe_allow_html=True)

# The Streamlit multi-page app natively uses the `pages/` directory.
# This page acts as the default landing page.
st.title("💸 PhonePe Business Intelligence Portal")
st.markdown("""
Welcome to the internal analytics dashboard. Use the sidebar to navigate through the modules:

1. **Executive Dashboard**: Top-level KPIs and business summaries.
2. **Transaction Analytics**: Deep dive into volumes and trends.
3. **Failure Analytics**: Root cause analysis for transaction drops.
4. **Business Growth**: Regional and merchant growth vectors.
5. **Customer Demographics**: Age and behavior metrics.
6. **Predictive Analytics**: Machine Learning risk flags.
7. **Insights**: Automated actionable business recommendations.

*Please select a page from the sidebar to begin.*
""")

from services.data_service import load_transactions_data
df = load_transactions_data()

if not df.empty:
    st.success("Data Warehouse Connection Simulated Successfully. Data Loaded.")
else:
    st.error("Failed to load Data Warehouse.")
