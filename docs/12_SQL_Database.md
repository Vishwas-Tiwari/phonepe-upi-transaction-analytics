# SQL Database Architecture

This document explains the architectural decisions behind the MySQL database design for the PhonePe Analytics platform.

## Why a Star Schema?
The raw datasets were flat, containing redundant string values (e.g., the string 'Axis Bank' repeated tens of thousands of times). We adopted a **Star Schema** approach.

### Why Every Table Exists
1. **Normalization & Storage Optimization**: By splitting out `dim_bank`, `dim_merchant`, `dim_location`, etc., we replace massive string columns with tiny integer Foreign Keys in the fact table. This drastically reduces the database footprint on disk and in memory.
2. **`dim_date` and `dim_time`**: Relational databases are notoriously slow at calculating dynamic date functions (like `DAYOFWEEK()`) on the fly for millions of rows. By pre-calculating `quarter`, `month`, and `is_weekend` into a Date dimension, filtering becomes highly performant.
3. **`fact_transactions`**: Exists to hold the quantifiable metrics (`amount_inr`, `failure_flag`, `fraud_flag`). It is the absolute center of the analytical universe.

### Why Every Relationship Exists
- **Many-to-One (Fact to Dimension)**: A single Bank (e.g., SBI) exists once in `dim_bank`, but can be linked to millions of transactions in `fact_transactions`. 
- **Dual Relationships**: The `dim_bank` table has two relationships to the fact table (`sender_bank_id` and `receiver_bank_id`). This is known as a *Role-Playing Dimension*. Power BI will consume this by creating two active/inactive links to the same table.

## Constraints & Referential Integrity
- **Primary Keys**: Every table has a strictly enforced Primary Key to ensure row uniqueness.
- **Foreign Keys**: `ON DELETE SET NULL` is used for most dimensions to ensure that if a merchant category is deleted from the dimension table, the historical transaction records in the fact table are not destroyed (preventing financial data loss). `ON DELETE CASCADE` is used for `dim_date`, as dates are structurally immutable.

## Indexing Strategy
To ensure analytical queries return in milliseconds rather than minutes, B-Tree indexes were applied to the fact table (`sql/indexes.sql`):
1. `date_id`
2. `merchant_id`
3. `transaction_status` / `failure_flag`
4. **Compound Index** on `(sender_location_id, date_id)` because regional temporal queries ("How many transactions failed in Delhi yesterday?") are the most common dashboard filters.

## How Power BI Will Consume the Model
Power BI operates optimally on Star Schemas using the VertiPaq engine.
1. The dimension tables will be loaded as **Lookup Tables** (1 side of the relationship).
2. The fact tables will be loaded as **Data Tables** (* side of the relationship).
3. Relationships will be set to **Single Cross-Filter Direction** (Dimension filters Fact) to prevent ambiguous filter paths and DAX performance issues.

## Why This Schema is Scalable
If PhonePe expands to tracking `device_ip_address` or `loyalty_points`, we simply add a new dimension (`dim_loyalty`) or a new column to the fact table. The core structure remains untouched. The integer-based foreign keys ensure that even if the fact table scales to billions of rows, join performance remains bounded.
