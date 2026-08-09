# 💸 PhonePe UPI Transaction Analytics & BI Portal

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Engineering-150458.svg)
![MySQL](https://img.shields.io/badge/MySQL-Star%20Schema-4479A1.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B.svg)

An enterprise-grade, end-to-end data analytics project simulating an internal PhonePe Business Intelligence environment. 

This project encompasses data auditing, cleaning, feature engineering, SQL database modeling (Star Schema), and an interactive Streamlit frontend to answer critical business questions regarding UPI transaction failures, revenue growth, and customer demographics.

## 🌐 Live Demo
Open the deployed dashboard at: https://vishwas-tiwari-phonepe-upi-transaction-anal-streamlitapp-ibbcxi.streamlit.app/Home

---

## 🎯 Project Goals

Designed as a portfolio showcase for a **Data Analyst / BI Architect** role at PhonePe, this pipeline answers three core business questions:
1. **Why are UPI transactions failing?** (Identifying problematic banks, states, and API timeouts).
2. **Where is our business growing?** (Revenue attribution by state, merchant category, and customer demographics).
3. **Can we predict high-risk transactions?** (Setting up the architecture for a future Machine Learning integration).

---

## 🏗️ Architecture & Tech Stack

### 1. Data Engineering (Python/Pandas)
- **Data Auditing**: Automated scripts (`audit.py`) to detect missing values, duplicates, and skewed distributions.
- **Data Cleaning (`src/pipeline.py`)**: Handles nulls, invalid states, negative amounts, and normalizes strings.
- **Feature Engineering**: Engineered time-based features (Hour, Weekend), calculated `failure_flag`, and binned `transaction_buckets` (Low/Med/High).

### 2. Data Modeling (MySQL)
Built a highly optimized **Star Schema** to compress millions of rows into a fast, queryable format for Power BI and Streamlit.
- **Fact Tables**: `fact_transactions`, `fact_transaction_insights`
- **Dimension Tables**: `dim_date`, `dim_time`, `dim_bank`, `dim_merchant`, `dim_location`, `dim_device_network`, `dim_demographics`
- Includes pre-aggregated SQL Views (`views.sql`) for rapid KPI retrieval.

### 3. Business Intelligence Portal (Streamlit)
A highly modular, production-ready Streamlit application that empowers executives to slice and dice data interactively.
- **Global Session State**: Filter the entire application by Date, Bank, State, and Merchant Category simultaneously.
- **Automated Insights**: Dynamically generates text-based business recommendations based on real-time data filters.
- **Caching**: Uses `@st.cache_data` to ensure sub-second UI responsiveness.

---

## 📂 Repository Structure

```text
phonepe-upi-transaction-analytics/
├── data/
│   ├── raw/                  # Original unstructured datasets
│   └── processed/            # Cleaned, feature-engineered CSVs ready for SQL
├── docs/                     # Comprehensive Project Documentation
│   ├── 02_Dataset_Report.md  # Audit findings
│   ├── 10_Cleaning_Log.md    # Cleaning methodology
│   ├── 13_ER_Diagram.md      # Database Entity-Relationship Map
│   └── 16_Streamlit_Dashboard.md # Streamlit UI/UX Guide
├── sql/
│   ├── schema.sql            # Table DDL definitions
│   ├── constraints.sql       # Foreign Key relationships
│   ├── indexes.sql           # B-Tree performance indexes
│   └── views.sql             # KPI aggregations
├── src/
│   └── pipeline.py           # Pandas ETL pipeline
└── streamlit/                # BI Dashboard Application
    ├── app.py                # Dashboard entry point
    ├── pages/                # 8 Analytical Modules
    ├── components/           # Reusable UI widgets
    └── services/             # Data Access Layer
```

---

## 🚀 How to Run Locally

### Prerequisites
- Python 3.9+
- `pip install pandas numpy streamlit plotly`

### 1. Run the ETL Pipeline
To clean the raw data and generate the analytics-ready datasets:
```bash
python src/pipeline.py
```

### 2. Launch the Analytics Dashboard
To open the interactive Streamlit portal in your browser:
```bash
streamlit run streamlit/app.py
```

---

## 📊 Dashboard Modules

1. **Executive Dashboard**: Top-level KPIs (Total Volume, Success vs Failure Rate).
2. **Transaction Analytics**: Deep dives into Merchant and Temporal trends (Treemaps, Hourly Trends).
3. **Failure Analytics**: Root cause isolation by State and Bank to identify infrastructure bottlenecks.
4. **Business Growth**: Revenue attribution by region and merchant category.
5. **Customer Demographics**: Age-group behavior and Average Transaction Value (ATV) tracking.
6. **Actionable Insights**: Dynamically generated, text-based strategic recommendations.

---

## 📝 Documentation
Documentation is treated as a first-class citizen in this project. Please explore the `docs/` folder to read the architectural decisions, SQL indexing strategies, and business logic behind every transformation.
