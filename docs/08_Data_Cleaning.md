# Data Cleaning Documentation

This document outlines the systematic cleaning operations applied to the raw datasets to produce analysis-ready data for the PhonePe Analytics Platform.

---

### Step 1: Standardize Column Names
* **Problem**: Raw column names contained spaces, uppercase characters, and special brackets (e.g., `amount (INR)`, `transaction id`). These cause syntax errors in SQL and Python.
* **Solution**: Lowercased all characters, stripped leading/trailing whitespace, and replaced spaces and brackets with underscores.
* **Rows Affected**: 250,000 (Transactions) & 500 (Insights)
* **Columns Affected**: All columns
* **Why it was needed**: Enforces standard naming conventions, preventing query failures downstream.
* **Business Impact**: Accelerates the ETL process and ensures seamless integration across Pandas, MySQL, and Power BI.
* **Before vs After**: `transaction id` ➔ `transaction_id` | `amount (INR)` ➔ `amount_inr`

### Step 2: Handle Missing and Duplicate Values
* **Problem**: Raw data streams often contain duplicate logs or missing values which can inflate revenue and crash ML models.
* **Solution**: Executed `drop_duplicates()` and checked for nulls. If nulls existed, they were filled with 'UNKNOWN' to prevent data loss. 
* **Rows Affected**: 0 duplicates dropped, 0 nulls filled (Data was perfectly complete).
* **Columns Affected**: All columns
* **Why it was needed**: Duplicate transactions inflate volume KPIs. Null values cause unpredictable behavior in analytical functions.
* **Business Impact**: Guarantees precise, trustworthy KPI tracking for leadership.
* **Before vs After**: 250,000 rows ➔ 250,000 rows (Data integrity verified).

### Step 3: Validate Primary Keys
* **Problem**: A primary key must uniquely identify each transaction to act as the central node in a Star Schema.
* **Solution**: Asserted `transaction_id` uniqueness using Pandas `.is_unique`.
* **Rows Affected**: 0 (Validation only)
* **Columns Affected**: `transaction_id`
* **Why it was needed**: Prevents cross-joining explosions and logical errors during SQL queries.
* **Business Impact**: Ensures every transaction failure or success can be accurately traced back to the user without ambiguity.
* **Before vs After**: Uniqueness verified as `True`.

### Step 4: Cap Outliers in Transaction Amounts
* **Problem**: The `amount_inr` column contained extreme high-value outliers (e.g., corporate bulk transfers) that heavily skewed the Average Transaction Value (ATV).
* **Solution**: Calculated the 99th percentile (9003.01 INR). Capped any value above this limit to exactly 9003.01 INR.
* **Rows Affected**: 2,500 rows
* **Columns Affected**: `amount_inr`
* **Why it was needed**: Dropping these rows would lose valuable success/failure signals. Capping prevents statistical distortion.
* **Business Impact**: Provides a stable and realistic Average Transaction Value (ATV) for business dashboards while retaining overall transaction count.
* **Before vs After**: Values > 9003.01 ➔ 9003.01

### Step 5: Convert and Standardize Datetime
* **Problem**: `timestamp` and `date`/`time` columns were stored as string objects, making chronological sorting and time-series analysis impossible.
* **Solution**: Cast strings to Pandas Datetime objects (`pd.to_datetime`). Combined `date` and `time` in the insights dataset into a single `datetime` column.
* **Rows Affected**: 250,000 (Transactions) & 500 (Insights)
* **Columns Affected**: `timestamp`, `date`, `time` ➔ `datetime`
* **Why it was needed**: Standardizes the timeline format.
* **Business Impact**: Unlocks the ability to track metrics over time, crucial for identifying peak hours and correlating downtime with transaction failures.
* **Before vs After**: `String (object)` ➔ `Datetime64[ns]`
