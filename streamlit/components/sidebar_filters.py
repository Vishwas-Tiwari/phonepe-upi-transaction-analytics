"""
Purpose: Renders global sidebar filters for the Streamlit application.
Dependencies: streamlit
"""
import streamlit as st

def render_sidebar_filters(df):
    """
    Renders the sidebar filters and saves them to session state.
    Returns a dictionary of selected filters.
    """
    st.sidebar.header("Global Filters")
    
    # Check if df is loaded
    if df.empty:
        st.sidebar.warning("No data available for filtering.")
        return {}
    
    # Date Range
    if 'date' in df.columns:
        min_date = df['date'].min()
        max_date = df['date'].max()
        dates = st.sidebar.date_input("Select Date Range", [min_date, max_date], min_value=min_date, max_value=max_date)
        start_date = dates[0] if len(dates) > 0 else min_date
        end_date = dates[1] if len(dates) > 1 else max_date
    else:
        start_date, end_date = None, None
        
    # State Filter
    states = []
    if 'sender_state' in df.columns:
        states = st.sidebar.multiselect("State", options=sorted(df['sender_state'].dropna().unique()))
        
    # Bank Filter
    banks = []
    if 'sender_bank' in df.columns:
        banks = st.sidebar.multiselect("Bank", options=sorted(df['sender_bank'].dropna().unique()))
        
    # Category Filter
    categories = []
    if 'merchant_category' in df.columns:
        categories = st.sidebar.multiselect("Merchant Category", options=sorted(df['merchant_category'].dropna().unique()))
        
    # Status Filter
    statuses = []
    if 'transaction_status' in df.columns:
        statuses = st.sidebar.multiselect("Transaction Status", options=sorted(df['transaction_status'].dropna().unique()))
        
    filters = {
        'start_date': start_date,
        'end_date': end_date,
        'state': states,
        'bank': banks,
        'category': categories,
        'status': statuses
    }
    
    # Save to session state
    st.session_state['global_filters'] = filters
    
    return filters
