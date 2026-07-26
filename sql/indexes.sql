-- ====================================================
-- INDEXES: Performance Optimization for Analytics
-- ====================================================

-- Fact Table Indexes (Targeting high cardinality and common WHERE clauses)
CREATE INDEX idx_fact_tx_date ON fact_transactions(date_id);
CREATE INDEX idx_fact_tx_merchant ON fact_transactions(merchant_id);
CREATE INDEX idx_fact_tx_status ON fact_transactions(transaction_status);
CREATE INDEX idx_fact_tx_fraud ON fact_transactions(fraud_flag);
CREATE INDEX idx_fact_tx_failure ON fact_transactions(failure_flag);

-- Compound Indexes for Dashboard Filters
-- Often filtering by State (Location) and Date
CREATE INDEX idx_compound_loc_date ON fact_transactions(sender_location_id, date_id);

-- Insights Table Indexes
CREATE INDEX idx_insight_date ON fact_transaction_insights(date_id);
CREATE INDEX idx_insight_failure ON fact_transaction_insights(failure_flag);

-- Dimension Table Indexes
-- Dimension tables are small, but indexing the logical lookup columns speeds up ETL updates
CREATE INDEX idx_dim_bank_name ON dim_bank(bank_name);
CREATE INDEX idx_dim_merchant_cat ON dim_merchant(merchant_category);
CREATE INDEX idx_dim_date_full ON dim_date(full_date);
