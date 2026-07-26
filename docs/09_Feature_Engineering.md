# Feature Engineering

This document details all the derived features created during the data cleaning pipeline. These features are designed to directly answer business questions and serve as inputs for BI dashboards and Machine Learning models.

---

### `hour`
* **Formula**: Extracted directly from the `timestamp` / `datetime` column (`dt.hour`).
* **Business Meaning**: Represents the hour of the day (0-23) the transaction was initiated.
* **Used In SQL?**: Yes (For grouping peak hours).
* **Used In Dashboard?**: Yes (Peak traffic analysis).
* **Used In ML?**: Yes (Failure prediction based on network load).
* **Used In KPI?**: No.
* **Used In Visualization?**: Yes (Line charts showing volume over time).

### `day`
* **Formula**: Extracted from the `timestamp` / `datetime` column (`dt.day`).
* **Business Meaning**: The day of the month (1-31).
* **Used In SQL?**: Yes.
* **Used In Dashboard?**: Yes (End-of-month volume spikes).
* **Used In ML?**: Yes.
* **Used In KPI?**: No.
* **Used In Visualization?**: Yes.

### `month`
* **Formula**: Extracted from the `timestamp` / `datetime` column (`dt.month`).
* **Business Meaning**: The month of the year (1-12).
* **Used In SQL?**: Yes (Monthly aggregations).
* **Used In Dashboard?**: Yes (Month-over-Month growth).
* **Used In ML?**: Yes.
* **Used In KPI?**: Yes (MoM Volume/Revenue).
* **Used In Visualization?**: Yes.

### `quarter`
* **Formula**: Extracted from the `timestamp` / `datetime` column (`dt.quarter`).
* **Business Meaning**: The fiscal quarter (1-4).
* **Used In SQL?**: Yes.
* **Used In Dashboard?**: Yes.
* **Used In ML?**: No.
* **Used In KPI?**: Yes (Quarterly reporting).
* **Used In Visualization?**: Yes.

### `derived_is_weekend`
* **Formula**: `1` if day of week is Saturday or Sunday, else `0`.
* **Business Meaning**: Identifies weekend spending patterns vs weekday patterns.
* **Used In SQL?**: Yes.
* **Used In Dashboard?**: Yes (Slicer).
* **Used In ML?**: Yes (Feature indicating leisure spending).
* **Used In KPI?**: No.
* **Used In Visualization?**: Yes (Bar charts comparing avg weekend vs weekday amounts).

### `failure_flag`
* **Formula**: `1` if `transaction_status` != 'SUCCESS' (or `is_successful` == 'No'), else `0`.
* **Business Meaning**: Standardized binary indicator of a transaction failure.
* **Used In SQL?**: Yes (Calculating failure rate: `SUM(failure_flag)/COUNT(*)`).
* **Used In Dashboard?**: Yes (Overall Failure Rate KPI).
* **Used In ML?**: Yes (Serves as the primary Target Variable for failure prediction models).
* **Used In KPI?**: Yes.
* **Used In Visualization?**: Yes.

### `transaction_bucket`
* **Formula**: 'Low Value' (< 500), 'Medium Value' (500 - 1999), 'High Value' (>= 2000).
* **Business Meaning**: Categorizes users based on their spending power and risk profile.
* **Used In SQL?**: Yes (GROUP BY analysis).
* **Used In Dashboard?**: Yes (Donut chart showing transaction distribution).
* **Used In ML?**: Yes (Categorical feature).
* **Used In KPI?**: No.
* **Used In Visualization?**: Yes.

### `high_value_flag`
* **Formula**: `1` if `amount_inr` >= 2000, else `0`.
* **Business Meaning**: Highlights premium transactions which contribute the most to top-line volume.
* **Used In SQL?**: Yes.
* **Used In Dashboard?**: Yes.
* **Used In ML?**: Yes (Fraud models heavily weight high-value transfers).
* **Used In KPI?**: Yes (High Value Transaction Ratio).
* **Used In Visualization?**: No.

### `low_value_flag`
* **Formula**: `1` if `amount_inr` < 500, else `0`.
* **Business Meaning**: Highlights micro-transactions, commonly associated with high-frequency QR code payments (P2M).
* **Used In SQL?**: Yes.
* **Used In Dashboard?**: Yes.
* **Used In ML?**: Yes.
* **Used In KPI?**: Yes.
* **Used In Visualization?**: No.

### `is_same_bank`
* **Formula**: `1` if `sender_bank` == `receiver_bank`, else `0`.
* **Business Meaning**: Determines if the transaction is intra-bank. Intra-bank transfers typically bypass external network nodes and have higher success rates.
* **Used In SQL?**: Yes.
* **Used In Dashboard?**: Yes.
* **Used In ML?**: Yes (Highly predictive of transaction success).
* **Used In KPI?**: No.
* **Used In Visualization?**: Yes (Success rate comparison).
