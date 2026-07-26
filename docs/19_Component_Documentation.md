# Component & API Documentation

This document describes the reusable components and data functions powering the Streamlit Application.

## Data Services (`services/data_service.py`)

### `load_transactions_data()`
* **Purpose**: Retrieves the 250,000-row fact table.
* **SQL Equivalent**: `SELECT * FROM fact_transactions`
* **Caching**: `@st.cache_data(ttl=3600)`. Memory is cleared hourly to fetch fresh data.
* **Error Handling**: Implements `try/except` to prevent app crashing if the `processed/` directory is missing. Returns an empty DataFrame upon failure, triggering safe fallback warnings in the UI.

### `apply_global_filters(df, filters)`
* **Purpose**: Applies complex boolean filtering to the main DataFrame based on user sidebar input.
* **Inputs**: A Pandas DataFrame and a Python dictionary containing filter criteria.
* **Outputs**: A subset DataFrame.
* **Performance**: Utilizes vectorized Pandas masking (`isin()`, `>=`, `<=`) for instant filtering instead of iterating over rows.

## UI Components (`components/`)

### `render_sidebar_filters(df)`
* **Purpose**: Mounts the dynamic filtering UI.
* **Logic**: Automatically scans the DataFrame columns (e.g., `sender_state`, `sender_bank`) to generate the exact, deduplicated lists for the Dropdown Selectors. Meaning if a new bank is added to the database, the dropdown updates automatically without code changes.

### `render_insights_box(insight_text, type)`
* **Purpose**: Standardizes the styling for automated business intelligence callouts.
* **Inputs**: The string text of the insight, and a `type` string (`info`, `warning`, `success`) to dictate the color/icon.
* **Business Value**: Prevents the dashboard from just being a "dump of charts" and actively guides the executive to the "So What?" behind the data.
