-- ====================================================
-- VIEWS: Pre-aggregated Analytical Views
-- ====================================================
-- These views are designed to abstract complex joins and aggregations,
-- providing a clean, human-readable interface for our dashboards.

-- ----------------------------------------------------
-- 1. Daily KPI Summary View
-- Business Purpose: Pre-calculates top-level daily metrics (volume, failures, fraud) 
-- to ensure the executive dashboard loads instantly without querying the raw fact table.
-- ----------------------------------------------------
CREATE OR REPLACE VIEW vw_daily_kpi_summary AS
WITH daily_metrics AS (
    -- Step 1: Aggregate raw transaction data by date
    SELECT 
        date_id,
        COUNT(transaction_id) AS total_transactions,
        SUM(amount_inr)       AS total_volume_inr,
        SUM(failure_flag)     AS failed_transactions,
        SUM(fraud_flag)       AS fraudulent_transactions
    FROM 
        fact_transactions
    GROUP BY 
        date_id
)
-- Step 2: Join with the date dimension to expose the actual human-readable date
SELECT 
    d.full_date,
    dm.total_transactions,
    dm.total_volume_inr,
    dm.failed_transactions,
    dm.fraudulent_transactions,
    -- We use NULLIF to prevent "Division by Zero" errors if there are no transactions on a given day
    (dm.failed_transactions / NULLIF(dm.total_transactions, 0)) * 100 AS failure_rate_pct
FROM 
    daily_metrics dm
JOIN 
    dim_date d 
    ON dm.date_id = d.date_id;

-- ----------------------------------------------------
-- 2. Bank Performance View
-- Business Purpose: Evaluates the reliability of sender banks by 
-- calculating their individual transaction failure rates.
-- ----------------------------------------------------
CREATE OR REPLACE VIEW vw_bank_performance AS
WITH bank_metrics AS (
    -- Step 1: Calculate total and failed transactions per sender bank
    SELECT 
        sender_bank_id,
        COUNT(transaction_id) AS tx_count,
        SUM(failure_flag)     AS failures
    FROM 
        fact_transactions
    GROUP BY 
        sender_bank_id
)
-- Step 2: Map the internal bank IDs to the actual bank names for the business users
SELECT 
    b.bank_name AS sender_bank,
    bm.tx_count,
    bm.failures,
    -- Calculate failure rate, again protecting against division by zero
    (bm.failures / NULLIF(bm.tx_count, 0)) * 100 AS failure_rate
FROM 
    bank_metrics bm
JOIN 
    dim_bank b 
    ON bm.sender_bank_id = b.bank_id;
