"""
Purpose: Production-quality data cleaning and feature engineering pipeline for PhonePe Analytics.
Inputs: data/raw/upi_transactions_2024.csv, data/raw/upi_transaction_insights_dataset.csv
Outputs: data/processed/cleaned_upi_transactions_2024.csv, data/processed/cleaned_upi_insights.csv
Author: PhonePe Senior Data Engineer
"""

import pandas as pd
import numpy as np
import logging
import os

# -----------------------------------------------------------------------------
# Setup Logging
# -----------------------------------------------------------------------------
os.makedirs('logs', exist_ok=True)
logging.basicConfig(
    filename='logs/cleaning.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_step(message):
    """Helper for logging."""
    logging.info(message)
    print(message)

# -----------------------------------------------------------------------------
# Modular Functions
# -----------------------------------------------------------------------------

def load_data(filepath):
    """Loads CSV file into a Pandas DataFrame."""
    try:
        df = pd.read_csv(filepath)
        log_step(f"Successfully loaded {filepath}. Shape: {df.shape}")
        return df
    except Exception as e:
        logging.error(f"Error loading {filepath}: {e}")
        raise

def standardize_columns(df):
    """Standardizes column names to lowercase and replaces spaces with underscores."""
    old_cols = list(df.columns)
    df.columns = [col.strip().lower().replace(' ', '_').replace('(', '').replace(')', '') for col in df.columns]
    log_step(f"Standardized columns. Example mapping: {old_cols[0]} -> {df.columns[0]}")
    return df

def validate_primary_key(df, key_col):
    """Ensures primary key is unique."""
    if key_col in df.columns:
        is_unique = df[key_col].is_unique
        log_step(f"Primary key '{key_col}' uniqueness check: {is_unique}")
        if not is_unique:
            logging.warning(f"Duplicate primary keys found in {key_col}.")
    return df

def handle_missing_and_duplicates(df):
    """Drops duplicates and handles missing values."""
    initial_rows = len(df)
    df = df.drop_duplicates()
    dupes_dropped = initial_rows - len(df)
    
    null_counts = df.isnull().sum()
    total_nulls = null_counts.sum()
    
    if total_nulls > 0:
        # In a real scenario, we'd impute. Here we log and drop or fill.
        # Based on our audit, there are 0 missing values, but we build for robustness.
        df = df.fillna('UNKNOWN')
        log_step(f"Filled {total_nulls} missing values across all columns with 'UNKNOWN'.")
    else:
        log_step("No missing values found.")
        
    log_step(f"Dropped {dupes_dropped} duplicate rows.")
    return df

def cap_outliers(df, col, upper_percentile=0.99):
    """Caps numeric outliers at a given upper percentile."""
    if col in df.columns and pd.api.types.is_numeric_dtype(df[col]):
        upper_limit = df[col].quantile(upper_percentile)
        outliers_count = (df[col] > upper_limit).sum()
        df[col] = np.where(df[col] > upper_limit, upper_limit, df[col])
        log_step(f"Capped {outliers_count} outliers in '{col}' at {upper_limit:.2f} (99th percentile).")
    return df

def clean_transactions_data(df):
    """Specific cleaning and feature engineering for the 2024 transactions dataset."""
    log_step("--- Starting Transactions Data Processing ---")
    
    df = standardize_columns(df)
    df = handle_missing_and_duplicates(df)
    df = validate_primary_key(df, 'transaction_id')
    
    # Standardize specific columns if they differ from expectations
    if 'amount_inr' in df.columns:
        df = cap_outliers(df, 'amount_inr')

    # Convert Datetime
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
        log_step("Converted 'timestamp' to datetime objects.")
        
        # Feature Engineering: Time based
        df['hour'] = df['timestamp'].dt.hour
        df['day'] = df['timestamp'].dt.day
        df['month'] = df['timestamp'].dt.month
        df['quarter'] = df['timestamp'].dt.quarter
        # If is_weekend isn't present or we want to recreate it
        df['derived_is_weekend'] = df['timestamp'].dt.dayofweek.isin([5, 6]).astype(int)
        log_step("Derived temporal features (hour, day, month, quarter, weekend).")

    # Feature Engineering: Failure Flag
    if 'transaction_status' in df.columns:
        df['failure_flag'] = np.where(df['transaction_status'].str.upper() != 'SUCCESS', 1, 0)
        log_step("Derived 'failure_flag' from 'transaction_status'.")

    # Feature Engineering: Transaction Buckets
    if 'amount_inr' in df.columns:
        conditions = [
            (df['amount_inr'] < 500),
            (df['amount_inr'] >= 500) & (df['amount_inr'] < 2000),
            (df['amount_inr'] >= 2000)
        ]
        choices = ['Low Value', 'Medium Value', 'High Value']
        df['transaction_bucket'] = np.select(conditions, choices, default='Unknown')
        
        df['high_value_flag'] = np.where(df['amount_inr'] >= 2000, 1, 0)
        df['low_value_flag'] = np.where(df['amount_inr'] < 500, 1, 0)
        log_step("Derived 'transaction_bucket', 'high_value_flag', 'low_value_flag'.")

    # Feature Engineering: Same Bank
    if 'sender_bank' in df.columns and 'receiver_bank' in df.columns:
        df['is_same_bank'] = (df['sender_bank'] == df['receiver_bank']).astype(int)
        log_step("Derived 'is_same_bank' feature.")

    return df

def clean_insights_data(df):
    """Specific cleaning and feature engineering for the insights dataset."""
    log_step("--- Starting Insights Data Processing ---")
    
    df = standardize_columns(df)
    df = handle_missing_and_duplicates(df)
    df = validate_primary_key(df, 'transaction_id')
    
    # Feature Engineering: Combined Datetime
    if 'date' in df.columns and 'time' in df.columns:
        df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'], errors='coerce')
        log_step("Created unified 'datetime' column.")
        
        df['hour'] = df['datetime'].dt.hour
        df['day'] = df['datetime'].dt.day
        df['month'] = df['datetime'].dt.month
        df['quarter'] = df['datetime'].dt.quarter
    
    # Feature Engineering: Failure Flag
    if 'is_successful' in df.columns:
        df['failure_flag'] = np.where(df['is_successful'].str.upper() == 'NO', 1, 0)
        log_step("Derived 'failure_flag' from 'is_successful'.")
        
    # Feature Engineering: Transaction Buckets
    if 'amount' in df.columns:
        conditions = [
            (df['amount'] < 500),
            (df['amount'] >= 500) & (df['amount'] < 2000),
            (df['amount'] >= 2000)
        ]
        choices = ['Low Value', 'Medium Value', 'High Value']
        df['transaction_bucket'] = np.select(conditions, choices, default='Unknown')
        log_step("Derived 'transaction_bucket'.")

    return df

# -----------------------------------------------------------------------------
# Main Execution
# -----------------------------------------------------------------------------
def main():
    log_step("Starting Data Cleaning Pipeline.")
    
    try:
        # 1. Process Transactions Dataset
        tx_path = 'data/raw/upi_transactions_2024.csv'
        tx_out_path = 'data/processed/cleaned_upi_transactions_2024.csv'
        
        if os.path.exists(tx_path):
            df_tx = load_data(tx_path)
            df_tx_cleaned = clean_transactions_data(df_tx)
            df_tx_cleaned.to_csv(tx_out_path, index=False)
            log_step(f"Saved cleaned transactions to {tx_out_path}.")
        else:
            logging.error(f"File not found: {tx_path}")

        # 2. Process Insights Dataset
        ins_path = 'data/raw/upi_transaction_insights_dataset.csv'
        ins_out_path = 'data/processed/cleaned_upi_insights.csv'
        
        if os.path.exists(ins_path):
            df_ins = load_data(ins_path)
            df_ins_cleaned = clean_insights_data(df_ins)
            df_ins_cleaned.to_csv(ins_out_path, index=False)
            log_step(f"Saved cleaned insights to {ins_out_path}.")
        else:
            logging.error(f"File not found: {ins_path}")
            
    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        print(f"Pipeline failed: {e}")
    
    log_step("Pipeline execution completed.")

if __name__ == "__main__":
    main()
