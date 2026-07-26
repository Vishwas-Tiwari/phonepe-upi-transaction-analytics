# UI/UX Design Guide

## Design Philosophy
The dashboard is designed for high-level business executives (PMs, VP of Analytics). It must be clean, responsive, and direct. Decorative charts are strictly prohibited. Every visualization must answer a specific business question.

## Color Theme & Branding
- **Primary Brand Color**: PhonePe Purple (`#5E21AC`). Used for headers, active tabs, and primary buttons.
- **Success Color**: Green. Used for positive KPIs (e.g., Success Rate, Revenue Growth).
- **Warning/Error Color**: Red. Used explicitly for Failure Rates and Fraud metrics.
- **Background**: Light Grey (`#F8F9FA`) to ensure high contrast for Plotly charts.

## Layout Components
1. **Sidebar Navigation**: Used strictly for global filters and page routing.
2. **Tabs (`st.tabs`)**: Used to condense information. Instead of having 10 charts scrolling infinitely downwards, related metrics (e.g., Hourly Trends vs Merchant Categories) are separated into horizontal tabs.
3. **Columns (`st.columns`)**: Used for the KPI metric ribbon at the top of the dashboard. Usually a 4-column layout for top-level stats.
4. **Expanders (`st.expander`)**: (Future use) Used to hide raw data tables behind a click, preventing UI clutter while maintaining data accessibility.

## Plotly Visualizations
- **Line Charts**: Used exclusively for temporal data (Daily/Monthly trends).
- **Bar Charts**: Used for categorical comparisons (e.g., State-wise revenue).
- **Treemaps**: Used for hierarchical data (e.g., Merchant Category breakdowns) to visually represent proportional dominance.
- **Pie/Donut Charts**: Used strictly when showing parts-of-a-whole (e.g., Success vs Failure ratio), restricted to 2-3 categories maximum to ensure readability.
