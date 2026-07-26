-- ====================================================
-- CONSTRAINTS: Foreign Key Definitions
-- ====================================================

-- fact_transactions constraints
ALTER TABLE fact_transactions
ADD CONSTRAINT fk_tx_date 
FOREIGN KEY (date_id) REFERENCES dim_date(date_id) ON DELETE CASCADE,

ADD CONSTRAINT fk_tx_time 
FOREIGN KEY (time_id) REFERENCES dim_time(time_id) ON DELETE CASCADE,

ADD CONSTRAINT fk_tx_sender_bank 
FOREIGN KEY (sender_bank_id) REFERENCES dim_bank(bank_id) ON DELETE SET NULL,

ADD CONSTRAINT fk_tx_receiver_bank 
FOREIGN KEY (receiver_bank_id) REFERENCES dim_bank(bank_id) ON DELETE SET NULL,

ADD CONSTRAINT fk_tx_location 
FOREIGN KEY (sender_location_id) REFERENCES dim_location(location_id) ON DELETE SET NULL,

ADD CONSTRAINT fk_tx_merchant 
FOREIGN KEY (merchant_id) REFERENCES dim_merchant(merchant_id) ON DELETE SET NULL,

ADD CONSTRAINT fk_tx_device 
FOREIGN KEY (device_network_id) REFERENCES dim_device_network(device_network_id) ON DELETE SET NULL,

ADD CONSTRAINT fk_tx_sender_demo 
FOREIGN KEY (sender_demographics_id) REFERENCES dim_demographics(demographics_id) ON DELETE SET NULL,

ADD CONSTRAINT fk_tx_receiver_demo 
FOREIGN KEY (receiver_demographics_id) REFERENCES dim_demographics(demographics_id) ON DELETE SET NULL;


-- fact_transaction_insights constraints
ALTER TABLE fact_transaction_insights
ADD CONSTRAINT fk_insight_date 
FOREIGN KEY (date_id) REFERENCES dim_date(date_id) ON DELETE CASCADE,

ADD CONSTRAINT fk_insight_time 
FOREIGN KEY (time_id) REFERENCES dim_time(time_id) ON DELETE CASCADE,

ADD CONSTRAINT fk_insight_merchant 
FOREIGN KEY (merchant_id) REFERENCES dim_merchant(merchant_id) ON DELETE SET NULL,

ADD CONSTRAINT fk_insight_location 
FOREIGN KEY (location_id) REFERENCES dim_location(location_id) ON DELETE SET NULL;
