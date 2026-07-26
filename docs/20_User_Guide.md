# Business User Guide

Welcome to the PhonePe Internal Analytics Portal. This guide explains how to navigate the platform to uncover business insights.

## Navigating the Application
The application is split into specialized modules accessible via the **Sidebar** on the left.
1. **Executive Dashboard**: Start here for your daily briefing. It shows high-level transaction volume, Average Transaction Value (ATV), and the overall Failure Rate.
2. **Transaction & Failure Analytics**: Use these pages to drill down into *why* the metrics are moving. If Failure Rate is high on the Executive Dashboard, go to Failure Analytics to see if a specific Bank or State is responsible.
3. **Business Growth & Demographics**: Use these pages for strategic planning, marketing campaigns, and identifying highly profitable user segments.

## Using Global Filters
At the top of the Sidebar, you will find the **Global Filters**. 
- **Date Range**: Restricts the entire application to a specific time window.
- **State & Bank**: Want to see how HDFC bank performed in Maharashtra? Select them in the dropdowns. 
- *Note: Filters are persistent. If you set a filter on the Home page, it will apply to the Executive Dashboard and all other pages automatically.*

## Automated Insights
Pay attention to the colored boxes below charts. The platform automatically calculates insights (e.g., "Highest Failure Bank: SBI") and generates text recommendations. This saves you time from manually exporting and pivoting data in Excel.

## Troubleshooting
- **No Data Available**: If a chart disappears or you see a warning, it means your current Filter combination resulted in 0 transactions (e.g., selecting a Date where no transactions occurred). Clear the filters to reset the view.
- **Slow Loading**: The first time you open the app, it reads millions of data points into memory. Subsequent clicks and filtering will be near-instantaneous.
