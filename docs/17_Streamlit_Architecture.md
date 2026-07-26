# Streamlit Application Architecture

This document details the modular structure of the Streamlit application. Placing all code inside `app.py` is an anti-pattern. We have adopted an enterprise directory structure.

## Folder Structure
```text
streamlit/
├── app.py                      # Main entry point and routing config
├── pages/                      # The 8 core analytical modules
│   ├── 01_Home.py
│   ├── 02_Executive_Dashboard.py
│   └── ...
├── components/                 # Reusable UI widgets
│   ├── metrics_card.py         # Standardized KPI rendering
│   └── sidebar_filters.py      # Global session state filtering
├── services/                   # Data Access Layer
│   └── data_service.py         # Handles CSV loading and caching
├── logs/                       # Application execution logs
└── styles/                     # (Future) Custom CSS injection
```

## Architectural Design Patterns

### 1. Separation of Concerns (SoC)
The `pages/` scripts contain **zero** data loading logic. All data retrieval is abstracted behind `services/data_service.py`. If we transition from local CSVs to a live MySQL database, we only need to modify `data_service.py`; the frontend UI pages remain completely untouched.

### 2. Global State Management
Filtering is handled universally. When a user selects a specific "Bank" in the sidebar via `components/sidebar_filters.py`, that filter is saved into Streamlit's `st.session_state` and applied globally across all pages using the `apply_global_filters()` function.

### 3. Caching Strategy
Loading a 250,000-row dataframe on every page load would cause severe performance degradation. We utilize `@st.cache_data(ttl=3600)` on the `load_transactions_data()` function. The dataframe is read from disk exactly once per hour, stored in RAM, and instantly served to the UI components.
