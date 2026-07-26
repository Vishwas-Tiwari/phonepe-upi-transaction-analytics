-- ====================================================
-- SCHEMA CREATION: PhonePe FinTech Analytics
-- ====================================================

-- 1. DIMENSION TABLES
-- ----------------------------------------------------

CREATE TABLE dim_date (
    date_id INT AUTO_INCREMENT PRIMARY KEY,
    full_date DATE NOT NULL,
    day INT NOT NULL,
    month INT NOT NULL,
    quarter INT NOT NULL,
    year INT NOT NULL,
    is_weekend TINYINT(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE dim_time (
    time_id INT AUTO_INCREMENT PRIMARY KEY,
    hour INT NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE dim_merchant (
    merchant_id INT AUTO_INCREMENT PRIMARY KEY,
    merchant_category VARCHAR(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE dim_bank (
    bank_id INT AUTO_INCREMENT PRIMARY KEY,
    bank_name VARCHAR(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE dim_location (
    location_id INT AUTO_INCREMENT PRIMARY KEY,
    state VARCHAR(100),
    location_type VARCHAR(50) -- e.g., Rural/Urban from Insights dataset
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE dim_device_network (
    device_network_id INT AUTO_INCREMENT PRIMARY KEY,
    device_type VARCHAR(50) NOT NULL,
    network_type VARCHAR(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE dim_demographics (
    demographics_id INT AUTO_INCREMENT PRIMARY KEY,
    age_group VARCHAR(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- 2. FACT TABLES
-- ----------------------------------------------------

CREATE TABLE fact_transactions (
    transaction_id VARCHAR(50) PRIMARY KEY,
    date_id INT NOT NULL,
    time_id INT NOT NULL,
    sender_bank_id INT,
    receiver_bank_id INT,
    sender_location_id INT,
    merchant_id INT,
    device_network_id INT,
    sender_demographics_id INT,
    receiver_demographics_id INT,
    
    -- Core Attributes
    transaction_type VARCHAR(50),
    amount_inr DECIMAL(10, 2) NOT NULL,
    transaction_status VARCHAR(50) NOT NULL,
    
    -- Engineered Features / Flags
    fraud_flag TINYINT(1) NOT NULL DEFAULT 0,
    failure_flag TINYINT(1) NOT NULL DEFAULT 0,
    high_value_flag TINYINT(1) NOT NULL DEFAULT 0,
    low_value_flag TINYINT(1) NOT NULL DEFAULT 0,
    is_same_bank TINYINT(1) NOT NULL DEFAULT 0,
    transaction_bucket VARCHAR(50)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE fact_transaction_insights (
    transaction_id VARCHAR(50) PRIMARY KEY,
    date_id INT NOT NULL,
    time_id INT NOT NULL,
    merchant_id INT,
    location_id INT,
    
    -- Attributes
    payment_mode VARCHAR(50),
    amount DECIMAL(10, 2) NOT NULL,
    is_successful VARCHAR(50) NOT NULL,
    
    -- Engineered Features
    failure_flag TINYINT(1) NOT NULL DEFAULT 0,
    transaction_bucket VARCHAR(50)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
