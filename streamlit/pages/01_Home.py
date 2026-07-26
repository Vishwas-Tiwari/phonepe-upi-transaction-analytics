"""
Purpose: Project Overview and Navigation Guide.
"""
import streamlit as st

st.set_page_config(page_title="Home", page_icon="🏠", layout="wide")

st.title("🏠 PhonePe Analytics - Home")

st.markdown("""
### Project Overview
This application serves as the interactive frontend for the PhonePe Data Analytics pipeline. It connects directly to the processed Data Warehouse.

### Business Questions Addressed
1. Why are UPI transactions failing?
2. Which states, banks, merchant categories, and customer demographics contribute the most to business growth?
3. Can we predict high-risk transactions before they fail?

### Dataset Summary
- **Transactions Database**: 2024 UPI records tracking amounts, demographics, device types, and failure flags.
- **Insights Database**: Additional aggregated sampling on payment modes (QR vs Contact).

### Architecture
The backend is built on a highly optimized MySQL Star Schema. This Streamlit application queries that schema dynamically and caches the results for sub-second filtering via the Sidebar.

### Navigation Guide
Please use the sidebar on the left to navigate between different analytical modules.
""")
