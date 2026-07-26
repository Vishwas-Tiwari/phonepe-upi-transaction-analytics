-- ====================================================
-- VIEWS: Pre-aggregated Analytical Views
-- ====================================================

-- 1. Daily KPI Summary View
-- Pre-aggregates daily metrics to speed up top-level dashboard load times.
CREATE OR REPLACE VIEW vw_daily_kpi_summary AS
SELECT 
    d.full_date,
    COUNT(f.transaction_id) AS total_transactions,
    SUM(f.amount_inr) AS total_volume_inr,
    SUM(f.failure_flag) AS failed_transactions,
    SUM(f.fraud_flag) AS fraudulent_transactions,
    (SUM(f.failure_flag) / COUNT(f.transaction_id)) * 100 AS failure_rate_pct
FROM fact_transactions f
JOIN dim_date d ON f.date_id = d.date_id
GROUP BY d.full_date;

-- 2. Bank Performance View
-- Tracks sender and receiver bank performance (success vs failure)
CREATE OR REPLACE VIEW vw_bank_performance AS
SELECT 
    b.bank_name AS sender_bank,
    COUNT(f.transaction_id) AS tx_count,
    SUM(f.failure_flag) AS failures,
    (SUM(f.failure_flag) / COUNT(f.transaction_id)) * 100 AS failure_rate
FROM fact_transactions f
JOIN dim_bank b ON f.sender_bank_id = b.bank_id
GROUP BY b.bank_name;
