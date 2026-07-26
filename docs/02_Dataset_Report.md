# Dataset Report

This report contains a comprehensive audit of the two primary datasets provided for the PhonePe FinTech Analytics Platform.

---

## 1. UPI Transaction Insights Dataset

**File Name:** `upi_transaction_insights_dataset.csv`

**Purpose:** Provides a high-level, aggregated or sampled view of UPI transactions, focusing on transaction dates, times, amounts, merchant categories, locations, and success status. Useful for high-level exploratory analysis of success rates.

**Number of Rows:** 500  
**Number of Columns:** 8  

**Column Names:** 
`transaction_id`, `date`, `time`, `amount`, `merchant_category`, `payment_mode`, `location_type`, `is_successful`

**Data Types:** 
- String (Object): `transaction_id`, `date`, `time`, `merchant_category`, `payment_mode`, `location_type`, `is_successful`
- Float (Float64): `amount`

**Business Meaning:** A snapshot of daily transactional data highlighting how different payment modes and locations affect transaction success.

**Primary Key:** `transaction_id` (Unique identifier for each transaction)  
**Candidate Keys:** `transaction_id`  
**Foreign Keys:** `transaction_id` (Could potentially map to a larger fact table, though this dataset functions independently as a sample)  

**Possible Relationships:** 
- Can be joined with the main 2024 transactions dataset via `transaction_id` (if they intersect).
- Can link to a `dim_merchant` table via `merchant_category`.

**Unique Values:**
- `transaction_id`: 500
- `date`: 265
- `time`: 422
- `amount`: 500
- `merchant_category`: 10
- `payment_mode`: 4
- `location_type`: 3
- `is_successful`: 2

**Duplicate Rows:** 0  
**Missing Values:** 0  
**Null Percentage:** 0.0%  

**Outliers:** 0 detected in the `amount` column (using 1.5 * IQR rule).  
**Invalid Values:** None detected. Data types are consistent.  

**Categorical Columns:** `merchant_category`, `payment_mode`, `location_type`, `is_successful`  
**Numerical Columns:** `amount`  
**Datetime Columns:** `date`, `time`  

**Target Variables:** `is_successful` (For predicting transaction success/failure)  

**Possible Derived Features:**
- `datetime`: Combining `date` and `time` into a single timestamp.
- `transaction_size_category`: Binning `amount` into High, Medium, and Low.
- `day_of_week`: Extracted from `date`.

**Recommended Cleaning:**
- Convert `date` to actual Datetime object.
- Convert `is_successful` from Yes/No string to Boolean (True/False or 1/0).
- Standardize the `amount` precision.

**Recommended SQL Table Name:** `stg_upi_insights`

**Business Importance:** 
Crucial for understanding how external factors (like location rural vs. urban) impact transaction success, which drives operational improvements.

**Risk in Data:** 
Sample size is extremely small (500 rows). It may not be statistically significant enough to represent the entire user base of a platform like PhonePe.

---

## 2. UPI Transactions 2024 Dataset

**File Name:** `upi_transactions_2024.csv`

**Purpose:** The core, comprehensive dataset containing detailed logs of 2024 UPI transactions, including sender/receiver demographics, bank details, device info, network, and fraud flags.

**Number of Rows:** 250,000  
**Number of Columns:** 17  

**Column Names:** 
`transaction id`, `timestamp`, `transaction type`, `merchant_category`, `amount (INR)`, `transaction_status`, `sender_age_group`, `receiver_age_group`, `sender_state`, `sender_bank`, `receiver_bank`, `device_type`, `network_type`, `fraud_flag`, `hour_of_day`, `day_of_week`, `is_weekend`

**Data Types:** 
- String (Object): `transaction id`, `timestamp`, `transaction type`, `merchant_category`, `transaction_status`, `sender_age_group`, `receiver_age_group`, `sender_state`, `sender_bank`, `receiver_bank`, `device_type`, `network_type`, `day_of_week`
- Integer (Int64): `amount (INR)`, `fraud_flag`, `hour_of_day`, `is_weekend`

**Business Meaning:** Provides a microscopic view of every transaction flow. It contains the raw metrics required to evaluate business growth, network stability, and fraudulent behavior.

**Primary Key:** `transaction id`  
**Candidate Keys:** `transaction id`  
**Foreign Keys:** `merchant_category` (to `dim_merchant`), `sender_bank` / `receiver_bank` (to `dim_bank`), `sender_state` (to `dim_location`).

**Possible Relationships:** 
- Central Fact Table in a Star Schema.
- Many-to-One relationship with dimension tables.

**Unique Values:**
- `transaction id`: 250,000
- `timestamp`: 248,610
- `transaction type`: 4
- `merchant_category`: 10
- `amount (INR)`: 10,355
- `transaction_status`: 2
- `sender_age_group`: 5
- `receiver_age_group`: 5
- `sender_state`: 10
- `sender_bank`: 8
- `receiver_bank`: 8
- `device_type`: 3
- `network_type`: 4
- `fraud_flag`: 2
- `hour_of_day`: 24
- `day_of_week`: 7
- `is_weekend`: 2

**Duplicate Rows:** 0  
**Missing Values:** 0  
**Null Percentage:** 0.0%  

**Outliers:** 
- `amount (INR)`: 21,171 outliers (approx 8.4% of data).
- `fraud_flag`: 480 outliers (indicates severe class imbalance for fraud detection).

**Invalid Values:** Need to verify if `amount (INR)` has any negative values during EDA.  

**Categorical Columns:** `transaction type`, `merchant_category`, `transaction_status`, `sender_age_group`, `receiver_age_group`, `sender_state`, `sender_bank`, `receiver_bank`, `device_type`, `network_type`, `day_of_week`  
**Numerical Columns:** `amount (INR)`, `hour_of_day`, `fraud_flag`, `is_weekend`  
**Datetime Columns:** `timestamp`  

**Target Variables:** 
- `transaction_status` (for success/failure prediction)
- `fraud_flag` (for fraud detection models)

**Possible Derived Features:**
- `is_same_bank`: Boolean if sender_bank == receiver_bank.
- `amount_percentile`: Ranking transaction amounts within a state or age group.

**Recommended Cleaning:**
- Rename `transaction id` to `transaction_id`.
- Rename `transaction type` to `transaction_type`.
- Rename `amount (INR)` to `amount_inr`.
- Cast `timestamp` to Datetime.

**Recommended SQL Table Name:** `fact_upi_transactions`

**Business Importance:** 
The definitive dataset for tracking volume, evaluating network provider stability (4G/5G vs success rate), understanding demographics, and preventing fraud.

**Risk in Data:** 
High number of outliers in the `amount` column could heavily skew average transaction values (ATV). The severe class imbalance in `fraud_flag` (480 / 250,000) will require synthetic sampling techniques (SMOTE) if used for Machine Learning.
