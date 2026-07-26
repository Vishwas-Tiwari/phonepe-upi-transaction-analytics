# Entity-Relationship Diagram

This visualizes the Star Schema architecture designed for the PhonePe Data Warehouse.

```mermaid
erDiagram
    fact_transactions ||--o{ dim_date : "date_id"
    fact_transactions ||--o{ dim_time : "time_id"
    fact_transactions ||--o{ dim_merchant : "merchant_id"
    fact_transactions ||--o{ dim_bank : "sender_bank_id"
    fact_transactions ||--o{ dim_bank : "receiver_bank_id"
    fact_transactions ||--o{ dim_location : "sender_location_id"
    fact_transactions ||--o{ dim_device_network : "device_network_id"
    fact_transactions ||--o{ dim_demographics : "sender_demographics_id"
    fact_transactions ||--o{ dim_demographics : "receiver_demographics_id"
    
    fact_transaction_insights ||--o{ dim_date : "date_id"
    fact_transaction_insights ||--o{ dim_time : "time_id"
    fact_transaction_insights ||--o{ dim_merchant : "merchant_id"
    fact_transaction_insights ||--o{ dim_location : "location_id"

    dim_date {
        int date_id PK
        date full_date
        int day
        int month
        int quarter
        int year
        tinyint is_weekend
    }

    dim_time {
        int time_id PK
        int hour
    }

    dim_merchant {
        int merchant_id PK
        varchar merchant_category
    }

    dim_bank {
        int bank_id PK
        varchar bank_name
    }

    dim_location {
        int location_id PK
        varchar state
        varchar location_type
    }

    dim_device_network {
        int device_network_id PK
        varchar device_type
        varchar network_type
    }

    dim_demographics {
        int demographics_id PK
        varchar age_group
    }

    fact_transactions {
        varchar transaction_id PK
        int date_id FK
        int time_id FK
        int sender_bank_id FK
        int receiver_bank_id FK
        int sender_location_id FK
        int merchant_id FK
        int device_network_id FK
        int sender_demographics_id FK
        int receiver_demographics_id FK
        varchar transaction_type
        decimal amount_inr
        varchar transaction_status
        tinyint fraud_flag
        tinyint failure_flag
        tinyint high_value_flag
        tinyint low_value_flag
        tinyint is_same_bank
        varchar transaction_bucket
    }

    fact_transaction_insights {
        varchar transaction_id PK
        int date_id FK
        int time_id FK
        int merchant_id FK
        int location_id FK
        varchar payment_mode
        decimal amount
        varchar is_successful
        tinyint failure_flag
        varchar transaction_bucket
    }
```
