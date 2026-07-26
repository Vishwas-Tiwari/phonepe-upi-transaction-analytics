# Power BI Integration & SQL Architecture

This document dictates how the backend SQL Star Schema interfaces with the frontend Power BI semantic model.

## 1. Relational to Semantic Mapping

### Fact Tables (Data Tables)
In Power BI, `fact_transactions` and `fact_transaction_insights` will be imported as the core **Data Tables**. These tables contain the numeric values (Amounts) and binary flags (Failure/Fraud) that will be aggregated. They will be placed at the bottom of the Power BI Relationship View (Waterfall layout).

### Dimension Tables (Lookup Tables)
Tables like `dim_bank`, `dim_location`, and `dim_date` will be imported as **Lookup Tables**. They contain the descriptive attributes used to slice, filter, and group the data. They will sit at the top of the Relationship View.

## 2. Power BI Relationship Configuration

- **Cardinality**: Every relationship between a Dimension table and a Fact table MUST be explicitly set to **1:Many (1:*)**. The Dimension table holds the `1` side (unique IDs), and the Fact table holds the `*` side (repeated IDs).
- **Cross Filter Direction**: Set strictly to **Single**. The filter must flow from the Dimension (Lookup) table down to the Fact (Data) table. Bi-directional filtering must be avoided to prevent ambiguous paths and performance degradation on large datasets.
- **Role-Playing Dimensions**: `dim_bank` and `dim_demographics` are joined twice to the fact table (Sender and Receiver). In Power BI, one relationship will be Active (e.g., Sender), and the other Inactive. We will use the `USERELATIONSHIP()` DAX function to activate the secondary path when calculating receiver metrics.

## 3. Required DAX Measures

Instead of relying on Power BI's implicit aggregations, we will explicitly define DAX measures for all KPIs. This ensures accuracy and reusability.

**Core Measures:**
1. `Total Transaction Volume` = `COUNTROWS(fact_transactions)`
2. `Total Revenue (INR)` = `SUM(fact_transactions[amount_inr])`
3. `Average Transaction Value (ATV)` = `AVERAGE(fact_transactions[amount_inr])`

**KPI Measures:**
4. `Total Failures` = `SUM(fact_transactions[failure_flag])`
5. `Failure Rate %` = `DIVIDE([Total Failures], [Total Transaction Volume], 0)`
6. `Total Fraud Cases` = `SUM(fact_transactions[fraud_flag])`
7. `Fraud Rate %` = `DIVIDE([Total Fraud Cases], [Total Transaction Volume], 0)`

**Time Intelligence (Future DAX):**
8. `Revenue MTD` = `TOTALMTD([Total Revenue (INR)], dim_date[full_date])`
9. `Revenue MoM Growth` = `DIVIDE([Revenue MTD] - [Revenue Last Month], [Revenue Last Month], 0)`

## 4. Scalability of the Architecture

This architecture is built for enterprise scale:
- **Storage**: By normalizing string categories into integer-based dimensions, the VertiPaq engine in Power BI can compress the data by up to 10x, keeping the .pbix file incredibly small and responsive.
- **Maintenance**: If a new bank enters the UPI ecosystem, it is simply appended to `dim_bank`. No historical data in the fact table needs updating.
- **Performance**: Integer-based joins between tables evaluate exponentially faster than string-based joins, enabling near-instant dashboard cross-filtering even with tens of millions of rows.
