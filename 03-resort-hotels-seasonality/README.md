# Seasonality in Resort Hotels: Occupancy, ADR and RevPAR

## Business question
Seaside resort hotels depend heavily on the season. How do occupancy, average daily rate (ADR) and
revenue per available room (RevPAR) change by month and year, and how much of annual revenue
comes from the peak season?

## Data
A synthetic model of a Black Sea resort town (2022-2024), 120 rooms, daily granularity
(`generate_data.py`).
> TODO: replace with real open data (national or regional tourism statistics) and cite the source and period.

## What I did
- Calculated occupancy, ADR, RevPAR and revenue
- Analysed seasonality by month and compared years
- Compared weekdays vs weekends
- Measured peak-season revenue share and year-over-year growth
- Exported `monthly_summary.csv` for the dashboard (see project 04)

## How to run
```bash
pip install pandas numpy matplotlib
python generate_data.py
python analysis.py
```

## Key findings
> TODO: write your findings: which months are the peak, how big is the weekend effect, what share of
> the year the high season generates, and what you would suggest (dynamic pricing, off-season promotions).

## Tech stack
Python, pandas, numpy, matplotlib
