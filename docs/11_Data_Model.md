# Data Model Definition

This document outlines the purpose, structure, and scale of every table designed for the PhonePe Analytics Data Warehouse. The architecture follows a robust **Star Schema**, optimized for analytical read-queries (OLAP) via Power BI.

---

## 1. `dim_date`
* **Purpose**: Master calendar table allowing time-based slicing and dicing.
* **Business Meaning**: Enables tracking MoM (Month-over-Month), YoY (Year-over-Year) growth, and weekend vs weekday spending behaviors.
* **Columns**: `date_id`, `full_date`, `day`, `month`, `quarter`, `year`, `is_weekend`
* **Primary Key**: `date_id`
* **Foreign Key**: None
* **Relationships**: One-to-Many with `fact_transactions` and `fact_transaction_insights`.
* **Fact or Dimension**: Dimension
* **Expected Number of Records**: ~365 (1 year of data for 2024).

## 2. `dim_time`
* **Purpose**: Stores time-of-day attributes.
* **Business Meaning**: Crucial for identifying peak transaction hours and correlating network congestion with failure rates.
* **Columns**: `time_id`, `hour`
* **Primary Key**: `time_id`
* **Foreign Key**: None
* **Relationships**: One-to-Many with fact tables.
* **Fact or Dimension**: Dimension
* **Expected Number of Records**: 24 (One for each hour of the day).

## 3. `dim_merchant`
* **Purpose**: Lookup table for merchant business categories.
* **Business Meaning**: Segments revenue by industry (e.g., Grocery, Fuel, Entertainment) to identify high-growth sectors.
* **Columns**: `merchant_id`, `merchant_category`
* **Primary Key**: `merchant_id`
* **Foreign Key**: None
* **Relationships**: One-to-Many with fact tables.
* **Fact or Dimension**: Dimension
* **Expected Number of Records**: ~10-20 categories.

## 4. `dim_bank`
* **Purpose**: Standardized list of banking institutions interacting with the UPI network.
* **Business Meaning**: Used to isolate bank-specific downtime. If a specific bank's failure rate spikes, alerts can be sent to their IT infrastructure team.
* **Columns**: `bank_id`, `bank_name`
* **Primary Key**: `bank_id`
* **Foreign Key**: None
* **Relationships**: One-to-Many with `fact_transactions` (Twice: sender_bank_id and receiver_bank_id).
* **Fact or Dimension**: Dimension
* **Expected Number of Records**: ~10-50 banks.

## 5. `dim_location`
* **Purpose**: Geographic lookup.
* **Business Meaning**: Maps state-wise penetration and allows for geographical visualization (chloropleth maps) in Power BI.
* **Columns**: `location_id`, `state`, `location_type`
* **Primary Key**: `location_id`
* **Foreign Key**: None
* **Relationships**: One-to-Many with fact tables.
* **Fact or Dimension**: Dimension
* **Expected Number of Records**: ~35 (Indian States and UTs).

## 6. `dim_device_network`
* **Purpose**: Groups technical transaction attributes.
* **Business Meaning**: Helps answer if certain devices (Android/iOS) or networks (3G/4G/5G) are more prone to transaction failures or fraud.
* **Columns**: `device_network_id`, `device_type`, `network_type`
* **Primary Key**: `device_network_id`
* **Foreign Key**: None
* **Relationships**: One-to-Many with `fact_transactions`.
* **Fact or Dimension**: Dimension
* **Expected Number of Records**: ~12 combinations (3 OS x 4 Networks).

## 7. `dim_demographics`
* **Purpose**: Age-based customer segmentation.
* **Business Meaning**: Understand which age demographics are the primary drivers of UPI adoption and Average Transaction Value (ATV).
* **Columns**: `demographics_id`, `age_group`
* **Primary Key**: `demographics_id`
* **Foreign Key**: None
* **Relationships**: One-to-Many with `fact_transactions` (Twice: sender and receiver).
* **Fact or Dimension**: Dimension
* **Expected Number of Records**: ~5-10 age brackets.

---

## 8. `fact_transactions`
* **Purpose**: The central fact table storing the core metrics of every UPI transaction in 2024.
* **Business Meaning**: The single source of truth for transaction volume, revenue, success rate, and fraud occurrences.
* **Columns**: `transaction_id`, `amount_inr`, `transaction_status`, `fraud_flag`, `failure_flag`, `is_same_bank`, `transaction_bucket`, plus 7 Foreign Keys.
* **Primary Key**: `transaction_id`
* **Foreign Key**: `date_id`, `time_id`, `sender_bank_id`, `receiver_bank_id`, `sender_location_id`, `merchant_id`, `device_network_id`, `sender_demographics_id`, `receiver_demographics_id`
* **Relationships**: Many-to-One with all dimension tables.
* **Fact or Dimension**: Fact
* **Expected Number of Records**: 250,000+

## 9. `fact_transaction_insights`
* **Purpose**: Secondary fact table tracking high-level insights and sampled payment modes.
* **Business Meaning**: Tracks the adoption of specific payment mechanisms (QR vs Contact).
* **Columns**: `transaction_id`, `payment_mode`, `amount`, `is_successful`, `failure_flag`, `transaction_bucket`, plus 4 Foreign Keys.
* **Primary Key**: `transaction_id`
* **Foreign Key**: `date_id`, `time_id`, `merchant_id`, `location_id`
* **Relationships**: Many-to-One with connected dimensions.
* **Fact or Dimension**: Fact
* **Expected Number of Records**: 500 (As per the sample dataset).
