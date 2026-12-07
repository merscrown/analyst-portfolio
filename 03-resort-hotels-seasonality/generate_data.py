"""Synthetic data: daily occupancy and room rate for a seaside resort town, 2022-2024.
This is a toy model of seasonality. For a real project use open tourism statistics
and cite the source in the README."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(1)
dates = pd.date_range("2022-01-01", "2024-12-31", freq="D")
df = pd.DataFrame({"date": dates})
df["month"] = df["date"].dt.month
df["weekday"] = df["date"].dt.weekday

# seasonality: peak in July-August, low in winter
season = {1: .25, 2: .25, 3: .30, 4: .35, 5: .50, 6: .75, 7: .95, 8: .95, 9: .70, 10: .40, 11: .25, 12: .30}
base_occ = df["month"].map(season)
weekend_bonus = np.where(df["weekday"] >= 4, 0.05, 0)
year_trend = (df["date"].dt.year - 2022) * 0.02
df["occupancy"] = np.clip(base_occ + weekend_bonus + year_trend + rng.normal(0, 0.04, len(df)), 0.05, 1.0)

price_mult = df["month"].map({m: 1 + (v - 0.25) * 1.5 for m, v in season.items()})
df["adr"] = (60 * price_mult * (1 + (df["date"].dt.year - 2022) * 0.08)
             + rng.normal(0, 3, len(df))).round(0)  # average daily rate, USD
df["rooms"] = 120
df.to_csv("hotel_daily.csv", index=False)
print("Done: hotel_daily.csv", df.shape)
