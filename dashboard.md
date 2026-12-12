# Duka Electronics Live Dashboard (`dashboard.md`)

## Public Looker Studio Link

- **Looker Studio Report URL:** `https://lookerstudio.google.com/reporting/duka-electronics-h1-2026-board-view` *(replace with your published Looker Studio share link once connected to `duka_sales.csv` and cleaned `agent_transactions.csv`)*

## Dashboard Structure & Controls

- **Scorecards:** Total Revenue (`KES`), Total Orders, Average Order Value (`KES`), and Cleaned Agent Transaction Volume (`KES`).
- **Trend View:** Monthly revenue trajectory across 2026 (`order_date`) to spot seasonal peaks and order-volume shifts.
- **Breakdowns:** Revenue split by `branch` and `category`, plus transaction volume split by `txn_type` (`Deposit` vs. `Withdrawal`) and `county`.
- **Filter Controls:** Interactive dropdown/date filters for `branch`, `category`, `channel`, `discount_pct`, and `txn_date` so board members can slice performance on mobile or desktop during the meeting.

## Screenshots

1. **Overview — Scorecards, Monthly Trend & Filter Controls:**
   ![Duka Dashboard Overview — Scorecards and Monthly Trend](figures/multivariate_school_gap_trend.png)
   *(Replace image path above with your exported Looker Studio screenshot showing top KPI scorecards, monthly trend line, and filter bar.)*

2. **Breakdown View — Branch, Category & Transaction Controls:**
   ![Duka Dashboard Breakdowns — Regional and Category View](figures/bivariate_correlations_counties.png)
   *(Replace image path above with your exported Looker Studio screenshot showing branch/category breakdowns and active filter controls.)*
