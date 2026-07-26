# Table & Column Dictionary

This document maps the final SQL schema back to the raw source columns, detailing data types, nullability, and business usage.

---

## 1. Fact Table: `fact_transactions`

| SQL Column | Source Dataset | Original Column | Transformation Applied | Data Type | Nullable? | Dashboard? | SQL? | KPIs? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `transaction_id` | 2024 Transactions | `transaction id` | Space replaced with underscore | `VARCHAR(50)` | No (PK) | Yes (Count) | Yes | Yes (Volume) |
| `date_id` | 2024 Transactions | `timestamp` | Extracted Date, mapped to `dim_date` | `INT` | No (FK) | Yes | Yes | Yes |
| `time_id` | 2024 Transactions | `timestamp` | Extracted Hour, mapped to `dim_time` | `INT` | No (FK) | Yes | Yes | No |
| `sender_bank_id` | 2024 Transactions | `sender_bank` | Normalized to `dim_bank` | `INT` | Yes (FK) | Yes | Yes | Yes |
| `receiver_bank_id` | 2024 Transactions | `receiver_bank` | Normalized to `dim_bank` | `INT` | Yes (FK) | Yes | Yes | Yes |
| `sender_location_id`| 2024 Transactions | `sender_state` | Normalized to `dim_location` | `INT` | Yes (FK) | Yes | Yes | Yes |
| `merchant_id` | 2024 Transactions | `merchant_category`| Normalized to `dim_merchant` | `INT` | Yes (FK) | Yes | Yes | No |
| `device_network_id` | 2024 Transactions | `device_type` + `network` | Combined into `dim_device_network` | `INT` | Yes (FK) | Yes | Yes | No |
| `sender_demographics_id`| 2024 Transactions | `sender_age_group` | Normalized to `dim_demographics` | `INT` | Yes (FK) | Yes | Yes | No |
| `receiver_demographics_id`|2024 Transactions| `receiver_age_group` | Normalized to `dim_demographics` | `INT` | Yes (FK) | Yes | Yes | No |
| `transaction_type` | 2024 Transactions | `transaction type` | Space replaced | `VARCHAR(50)` | Yes | Yes | Yes | No |
| `amount_inr` | 2024 Transactions | `amount (INR)` | Capped at 99th percentile | `DECIMAL` | No | Yes | Yes | Yes (Revenue)|
| `transaction_status`| 2024 Transactions | `transaction_status` | None | `VARCHAR(50)` | No | Yes | Yes | No |
| `fraud_flag` | 2024 Transactions | `fraud_flag` | Cast to TINYINT | `TINYINT(1)` | No | Yes | Yes | Yes |
| `failure_flag` | *Engineered* | *N/A* | 1 if status != SUCCESS | `TINYINT(1)` | No | Yes | Yes | Yes (Failure Rate)|
| `high_value_flag` | *Engineered* | *N/A* | 1 if amount >= 2000 | `TINYINT(1)` | No | Yes | Yes | Yes |
| `low_value_flag` | *Engineered* | *N/A* | 1 if amount < 500 | `TINYINT(1)` | No | Yes | Yes | Yes |
| `is_same_bank` | *Engineered* | *N/A* | 1 if sender_bank == receiver | `TINYINT(1)` | No | Yes | Yes | No |
| `transaction_bucket`| *Engineered* | *N/A* | Categorized amount into 3 bins | `VARCHAR(50)` | Yes | Yes | Yes | No |

## 2. Dimension Table Examples

| SQL Column | Source Dataset | Original Column | Transformation Applied | Data Type | Nullable? | Dashboard? | SQL? | KPIs? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `bank_name` | Both | `sender_bank` | Extracted unique values | `VARCHAR(100)`| No | Yes (Slicer) | Yes | No |
| `state` | Both | `sender_state` | Extracted unique values | `VARCHAR(100)`| Yes | Yes (Map) | Yes | No |
| `full_date` | Both | `timestamp` | Cast to Date | `DATE` | No | Yes (X-Axis) | Yes | No |
