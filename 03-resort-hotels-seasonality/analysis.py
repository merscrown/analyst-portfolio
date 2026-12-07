"""Seasonality analysis: occupancy, ADR, RevPAR. Also prepares a CSV for the dashboard."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("hotel_daily.csv", parse_dates=["date"])
df["year"] = df["date"].dt.year
df["revpar"] = df["occupancy"] * df["adr"]          # revenue per available room
df["revenue"] = df["revpar"] * df["rooms"]

monthly = (df.groupby(["year", "month"])
             .agg(occupancy=("occupancy", "mean"), adr=("adr", "mean"),
                  revpar=("revpar", "mean"), revenue=("revenue", "sum"))
             .reset_index())
monthly.to_csv("monthly_summary.csv", index=False)

# --- 1. Occupancy seasonality by year ---
fig, ax = plt.subplots(figsize=(8, 4))
for y, g in monthly.groupby("year"):
    ax.plot(g["month"], g["occupancy"] * 100, marker="o", label=str(y))
ax.set_xticks(range(1, 13))
ax.set_xlabel("Month"); ax.set_ylabel("Occupancy, %")
ax.set_title("Occupancy seasonality by year"); ax.legend()
plt.tight_layout(); plt.savefig("seasonality.png", dpi=150); plt.close()

# --- 2. Weekdays vs weekends ---
df["is_weekend"] = df["date"].dt.weekday >= 4
wk = df.groupby("is_weekend")[["occupancy", "adr"]].mean()
print("Weekdays vs weekends (Fri-Sun):\n", wk.round(2), "\n")

# --- 3. Year-over-year growth ---
yearly = df.groupby("year")["revenue"].sum()
print("Revenue by year, $ thousand:\n", (yearly / 1e3).round(0))
print("YoY growth, %:\n", (yearly.pct_change() * 100).round(1))

# --- 4. Share of revenue from peak season ---
peak = df[df["month"].isin([6, 7, 8, 9])].groupby("year")["revenue"].sum() / yearly
print("\nShare of revenue in June-September, %:\n", (peak * 100).round(1))
