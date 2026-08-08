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
    
    # Initialize session state variables if they don't exist to persist across pages
    if 'date_filter' not in st.session_state:
        if 'date' in df.columns:
            st.session_state['date_filter'] = (df['date'].min(), df['date'].max())
        else:
            st.session_state['date_filter'] = ()
    if 'state_filter' not in st.session_state:
        st.session_state['state_filter'] = []
    if 'bank_filter' not in st.session_state:
        st.session_state['bank_filter'] = []
    if 'category_filter' not in st.session_state:
        st.session_state['category_filter'] = []
    if 'status_filter' not in st.session_state:
        st.session_state['status_filter'] = []
    
    # Date Range
    if 'date' in df.columns:
        min_date = df['date'].min()
        max_date = df['date'].max()
        # Fallback in case session state has weird tuple lengths
        default_dates = st.session_state['date_filter']
        if not default_dates or len(default_dates) == 0:
             default_dates = (min_date, max_date)
             
        # Need to capture the return value and update state to avoid widget key bugs during page transitions
        dates = st.sidebar.date_input("Select Date Range", value=default_dates, min_value=min_date, max_value=max_date, format="DD/MM/YYYY")
        st.session_state['date_filter'] = dates
        
        start_date = dates[0] if len(dates) > 0 else min_date
        end_date = dates[1] if len(dates) > 1 else max_date
    else:
        start_date, end_date = None, None
        
    # State Filter
    states = []
    if 'sender_state' in df.columns:
        options = sorted(df['sender_state'].dropna().unique())
        # Ensure default values are still valid options
        default_states = [s for s in st.session_state['state_filter'] if s in options]
        states = st.sidebar.multiselect("State", options=options, default=default_states)
        st.session_state['state_filter'] = states
        
    # Bank Filter
    banks = []
    if 'sender_bank' in df.columns:
        options = sorted(df['sender_bank'].dropna().unique())
        default_banks = [b for b in st.session_state['bank_filter'] if b in options]
        banks = st.sidebar.multiselect("Bank", options=options, default=default_banks)
        st.session_state['bank_filter'] = banks
        
    # Category Filter
    categories = []
    if 'merchant_category' in df.columns:
        options = sorted(df['merchant_category'].dropna().unique())
        default_categories = [c for c in st.session_state['category_filter'] if c in options]
        categories = st.sidebar.multiselect("Merchant Category", options=options, default=default_categories)
        st.session_state['category_filter'] = categories
        
    # Status Filter
    statuses = []
    if 'transaction_status' in df.columns:
        options = sorted(df['transaction_status'].dropna().unique())
        default_statuses = [s for s in st.session_state['status_filter'] if s in options]
        statuses = st.sidebar.multiselect("Transaction Status", options=options, default=default_statuses)
        st.session_state['status_filter'] = statuses
        
    filters = {
        'start_date': start_date,
        'end_date': end_date,
        'state': states,
        'bank': banks,
        'category': categories,
        'status': statuses
    }
    
    return filters
