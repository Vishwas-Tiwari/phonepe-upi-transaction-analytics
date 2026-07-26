# Data Dictionary

This document details the metadata and usage context for every column across both datasets.

---

## 1. UPI Transactions 2024 Dataset

| Column Name | Meaning | Datatype | Example Value | Unique Values | Missing % |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`transaction id`** | Unique alphanumeric identifier for the transaction. | String | `TXN0000000001` | 250,000 | 0.0% |
| **`timestamp`** | Exact date and time when the transaction was initiated. | String | `2024-10-08 15:17:28` | 248,610 | 0.0% |
| **`transaction type`** | Mode of transfer (e.g., P2P, P2M). | String | `P2P` | 4 | 0.0% |
| **`merchant_category`** | The industry/category of the merchant receiving funds. | String | `Entertainment` | 10 | 0.0% |
| **`amount (INR)`** | The monetary value of the transaction in Indian Rupees. | Integer | `868` | 10,355 | 0.0% |
| **`transaction_status`** | The outcome of the transaction (Success/Failure). | String | `SUCCESS` | 2 | 0.0% |
| **`sender_age_group`** | Age bracket of the user sending the money. | String | `26-35` | 5 | 0.0% |
| **`receiver_age_group`** | Age bracket of the user receiving the money. | String | `18-25` | 5 | 0.0% |
| **`sender_state`** | Indian state where the sender is registered/located. | String | `Delhi` | 10 | 0.0% |
| **`sender_bank`** | The bank associated with the sender's UPI handle. | String | `Axis` | 8 | 0.0% |
| **`receiver_bank`** | The bank associated with the receiver's UPI handle. | String | `SBI` | 8 | 0.0% |
| **`device_type`** | OS of the device used by the sender. | String | `Android` | 3 | 0.0% |
| **`network_type`** | Cellular or Wi-Fi network used during the transaction. | String | `4G` | 4 | 0.0% |
| **`fraud_flag`** | Binary indicator if the transaction was flagged as fraudulent (1) or not (0). | Integer | `0` | 2 | 0.0% |
| **`hour_of_day`** | The hour (0-23) the transaction occurred. | Integer | `15` | 24 | 0.0% |
| **`day_of_week`** | The day of the week the transaction occurred. | String | `Tuesday` | 7 | 0.0% |
| **`is_weekend`** | Binary indicator if the day is Saturday/Sunday (1) or Weekday (0). | Integer | `0` | 2 | 0.0% |

### Usage Context & Engineering (Transactions 2024)

* **`transaction id`**: Business Importance: Critical for tracking. Can it be PK? **Yes**. Can it be FK? **No**. Dashboard? **Count only**. SQL? **Yes**. ML? **Drop**. Feature Engineering? **None**.
* **`timestamp`**: Business Importance: Crucial for time-series analysis. Can it be PK? **No**. ML? **Drop directly**. Feature Engineering? **Extract Year, Month, Day, seasonality indicators**.
* **`transaction type`**: Business Importance: Segregates business logic (P2P vs P2M). Dashboard? **Yes (Slicer)**. ML? **Yes**. Feature Engineering? **One-Hot Encoding**.
* **`merchant_category`**: Business Importance: Identifying profitable sectors. Dashboard? **Yes**. ML? **Yes**. Feature Engineering? **Target Encoding**.
* **`amount (INR)`**: Business Importance: Direct revenue metric. Dashboard? **Yes (Sum/Avg)**. ML? **Yes**. Feature Engineering? **Log transform, robust scaling for outliers**.
* **`transaction_status`**: Business Importance: Defines success rate KPIs. Dashboard? **Yes**. ML? **Target Variable**. Feature Engineering? **Label Encoding (1/0)**.
* **`sender_age_group`** & **`receiver_age_group`**: Business Importance: Demographic targeting. Dashboard? **Yes**. ML? **Yes**. Feature Engineering? **Ordinal Encoding (e.g., 18-25 = 1, 26-35 = 2)**.
* **`sender_state`**: Business Importance: Geo-penetration. Dashboard? **Yes (Map visual)**. ML? **Yes**. Feature Engineering? **Frequency Encoding**.
* **`sender_bank`** & **`receiver_bank`**: Business Importance: Tracking bank downtime/failures. Dashboard? **Yes**. Feature Engineering? **Create `same_bank` boolean**.
* **`device_type`** & **`network_type`**: Business Importance: Tech footprint and failure correlation. Dashboard? **Yes**. ML? **Yes**. Feature Engineering? **One-Hot Encoding**.
* **`fraud_flag`**: Business Importance: Risk management. Dashboard? **Yes**. ML? **Target Variable**. Feature Engineering? **None**.
* **`hour_of_day`**, **`day_of_week`**, **`is_weekend`**: Business Importance: Peak load analysis. Dashboard? **Yes**. ML? **Yes**. Feature Engineering? **Cyclical encoding (sin/cos) for hour_of_day**.

---

## 2. UPI Transaction Insights Dataset

| Column Name | Meaning | Datatype | Example Value | Unique Values | Missing % |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`transaction_id`** | Unique transaction identifier. | String | `TXN100000` | 500 | 0.0% |
| **`date`** | Date of the transaction. | String | `2024-09-13` | 265 | 0.0% |
| **`time`** | Time of the transaction. | String | `22:02` | 422 | 0.0% |
| **`amount`** | Value in INR. | Float | `1399.65` | 500 | 0.0% |
| **`merchant_category`** | Industry of the merchant. | String | `Fuel` | 10 | 0.0% |
| **`payment_mode`** | How the payment was initiated. | String | `QR` | 4 | 0.0% |
| **`location_type`** | Geography density (Rural/Urban). | String | `Rural` | 3 | 0.0% |
| **`is_successful`** | Success outcome. | String | `No` | 2 | 0.0% |

### Usage Context & Engineering (Insights Dataset)

* **`transaction_id`**: Can it be PK? **Yes**.
* **`date`** & **`time`**: Feature Engineering? **Combine into a single `DATETIME` column**. 
* **`amount`**: Business Importance: Average ticket size. ML? **Yes**. Feature Engineering? **Standard Scaling**.
* **`payment_mode`**: Business Importance: Tracks adoption of QR vs Contact. Dashboard? **Yes**. ML? **Yes**. Feature Engineering? **One-Hot Encoding**.
* **`location_type`**: Business Importance: Tracks rural penetration. Dashboard? **Yes**. ML? **Yes**. Feature Engineering? **Ordinal/One-Hot Encoding**.
* **`is_successful`**: Business Importance: Primary KPI. ML? **Target Variable**. Feature Engineering? **Map 'Yes'->1, 'No'->0**.
