# Streamlit Analytics Dashboard Overview

## Purpose
The Streamlit Analytics Dashboard serves as an internal Business Intelligence Portal for the PhonePe Data Analytics team. While Power BI will be used for rigid, standard reporting, this Streamlit application allows for rapid, interactive exploration of the data warehouse via Python.

## Business Questions Answered
The application is explicitly designed to answer the core project questions:
1. **Why are UPI transactions failing?** (Answered via the `Failure Analytics` page).
2. **Which states, banks, merchant categories, and customer demographics contribute the most to business growth?** (Answered via `Business Growth` and `Customer Demographics` pages).
3. **Can we predict high-risk transactions before they fail?** (Planned via the `Predictive Analytics` ML integration page).

## Key Features
- **Global Sidebar Filtering**: Allows executives to filter the entire application state by Date, Bank, State, and Status instantly.
- **Dynamic KPIs**: Real-time recalculation of Failure Rates and Average Transaction Value (ATV).
- **Automated Insights**: Every page dynamically highlights key business insights (e.g., "Worst Performing Bank") so that executives don't have to manually interpret every chart.
- **Modular Enterprise Architecture**: Follows strict separation of concerns, decoupling the data layer (`services/`) from the UI layer (`pages/` and `components/`).
