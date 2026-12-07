# Hotel Revenue Dashboard (Tableau Public / Power BI / Looker Studio)

## Business question
Give a hotel manager an interactive dashboard with the key metrics, seasonality and a year-over-year comparison.

## Data
`monthly_summary.csv` from project `03-resort-hotels-seasonality`
(columns: year, month, occupancy, adr, revpar, revenue).

## Dashboard structure
1. **KPI cards:** annual revenue, average occupancy, ADR, RevPAR
2. **Line chart:** occupancy by month, one line per year
3. **Bar chart:** revenue by month
4. **Year filter** and comparison with the previous year
5. **Table:** top 3 months by RevPAR

## How to build it (Tableau Public example)
1. Download Tableau Public (free) and connect to `monthly_summary.csv`
2. Create a calculated field for year-over-year growth
3. Build the charts and combine them into a dashboard, add a year filter
4. Publish it to Tableau Public and copy the link

(Power BI Desktop and Looker Studio work the same way: import the CSV, build the visuals, share the link.)

## Result
> TODO: add screenshots to a `screenshots/` folder and a link to the public dashboard.

## Business takeaways
> TODO: 3 short findings and recommendations for the hotel manager.

## Tech stack
Tableau Public (or Power BI / Looker Studio), CSV
