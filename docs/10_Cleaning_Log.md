# Cleaning Log Summary

This document serves as a human-readable summary of the automated logs generated during the execution of the ETL pipeline (`src/pipeline.py`). For the raw system logs, please refer to `logs/cleaning.log`.

---

## Execution Timestamp
**Date**: `2024-10-26` (Assuming execution date)

## Dataset 1: `upi_transactions_2024.csv`
- **Initial Load**: Successfully loaded from `data/raw/upi_transactions_2024.csv`.
- **Initial Shape**: 250,000 rows, 17 columns.
- **Standardization**: Converted all column names to standard lowercase format. Example: `transaction id` ➔ `transaction_id`.
- **Null Handling**: Checked for missing values. Found 0 missing values.
- **Deduplication**: Checked for duplicate rows. Dropped 0 rows.
- **Primary Key Validation**: Checked uniqueness of `transaction_id`. Result: `True` (Valid).
- **Outlier Handling**: Capped 2,500 statistical outliers in the `amount_inr` column at exactly 9003.01 INR (the 99th percentile).
- **Type Casting**: Converted `timestamp` from string to `Datetime64` objects.
- **Feature Engineering**: 
  - Derived temporal features (`hour`, `day`, `month`, `quarter`, `derived_is_weekend`).
  - Derived `failure_flag` based on `transaction_status`.
  - Derived volume indicators (`transaction_bucket`, `high_value_flag`, `low_value_flag`).
  - Derived `is_same_bank` correlation flag.
- **Final Output**: Saved successfully to `data/processed/cleaned_upi_transactions_2024.csv`.

---

## Dataset 2: `upi_transaction_insights_dataset.csv`
- **Initial Load**: Successfully loaded from `data/raw/upi_transaction_insights_dataset.csv`.
- **Initial Shape**: 500 rows, 8 columns.
- **Standardization**: Converted all column names to standard lowercase format. 
- **Null Handling**: Checked for missing values. Found 0 missing values.
- **Deduplication**: Checked for duplicate rows. Dropped 0 rows.
- **Primary Key Validation**: Checked uniqueness of `transaction_id`. Result: `True` (Valid).
- **Type Casting**: Merged `date` and `time` into a single, unified `datetime` column of type `Datetime64`.
- **Feature Engineering**: 
  - Derived `failure_flag` based on `is_successful`.
  - Derived `transaction_bucket` based on `amount`.
- **Final Output**: Saved successfully to `data/processed/cleaned_upi_insights.csv`.

---

## System Status
- **Errors Encountered**: None.
- **Status**: Pipeline execution completed successfully. Data is ready for SQL Data Modeling and Exploratory Data Analysis.
