"""
Purpose: Data Access Layer for the Streamlit Analytics Application.
Inputs: CSV files from data/processed/ (Simulating a MySQL connection).
Outputs: Cached Pandas DataFrames for use across all Streamlit pages.
Dependencies: pandas, streamlit, os
"""
import pandas as pd
import streamlit as st
import os
import logging

# Ensure logs directory exists
os.makedirs('logs', exist_ok=True)
logging.basicConfig(filename='logs/streamlit_app.log', level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

@st.cache_data(ttl=3600)
def load_transactions_data():
    """
    Loads and caches the primary transactions fact table.
    In a real production environment, this would execute a SQL query against MySQL.
    """
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    file_path = os.path.join(base_dir, 'data', 'processed', 'cleaned_upi_transactions_2024.csv')
    try:
        if not os.path.exists(file_path):
            st.error(f"Data file not found: {file_path}. Please run Module 2.")
            return pd.DataFrame()
        
        df = pd.read_csv(file_path)
        # Ensure timestamp is datetime
        if 'timestamp' in df.columns:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            df['date'] = df['timestamp'].dt.date
        
        logging.info(f"Loaded {len(df)} rows from {file_path}")
        return df
    except Exception as e:
        logging.error(f"Failed to load transactions data: {e}")
        st.error(f"Error loading transactions data: {e}")
        return pd.DataFrame()

@st.cache_data(ttl=3600)
def load_insights_data():
    """
    Loads and caches the secondary insights fact table.
    """
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    file_path = os.path.join(base_dir, 'data', 'processed', 'cleaned_upi_insights.csv')
    try:
        if not os.path.exists(file_path):
            st.warning(f"Data file not found: {file_path}")
            return pd.DataFrame()
        
        df = pd.read_csv(file_path)
        if 'datetime' in df.columns:
            df['datetime'] = pd.to_datetime(df['datetime'])
        
        logging.info(f"Loaded {len(df)} rows from {file_path}")
        return df
    except Exception as e:
        logging.error(f"Failed to load insights data: {e}")
        return pd.DataFrame()

def apply_global_filters(df, filters):
    """
    Applies global sidebar filters to the dataframe.
    Filters dict expects: start_date, end_date, state, bank, category, status
    """
    filtered_df = df.copy()
    
    if 'date' in filtered_df.columns:
        if filters.get('start_date'):
            filtered_df = filtered_df[filtered_df['date'] >= filters['start_date']]
        if filters.get('end_date'):
            filtered_df = filtered_df[filtered_df['date'] <= filters['end_date']]
            
    if filters.get('state') and 'sender_state' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['sender_state'].isin(filters['state'])]
        
    if filters.get('bank') and 'sender_bank' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['sender_bank'].isin(filters['bank'])]
        
    if filters.get('category') and 'merchant_category' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['merchant_category'].isin(filters['category'])]
        
    if filters.get('status') and 'transaction_status' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['transaction_status'].isin(filters['status'])]
        
    return filtered_df
