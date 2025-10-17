import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path
import numpy as np

csv_path = Path("host/telemetry_log.csv")
out_path = Path("docs/example_plot_scatter.png")

if not csv_path.exists():
    print("CSV not found:", csv_path)
    raise SystemExit(1)

# Read CSV and parse timestamps
df = pd.read_csv(csv_path, parse_dates=["timestamp_iso"], infer_datetime_format=True)
df = df.dropna(subset=["timestamp_iso"])
df["timestamp_iso"] = pd.to_datetime(df["timestamp_iso"], errors="coerce")
df = df.dropna(subset=["timestamp_iso"])

# Sort and aggregate identical timestamps
df = df.sort_values("timestamp_iso")
df = df.groupby("timestamp_iso", as_index=False).agg({
    "temperature": "mean",
    "humidity": "mean",
    "battery": "mean"
})

# Convert to numeric for rolling window (rolling by count; adjust window if needed)
df = df.reset_index(drop=True)
window = max(3, min(7, len(df)//2))  # adaptive window: between 3 and 7
# If too few points, window may be 3; rolling will handle it.

# Compute rolling mean for smooth trend
df['temp_smooth'] = df['temperature'].rolling(window=window, min_periods=1, center=True).mean()
df['hum_smooth']  = df['humidity'].rolling(window=window, min_periods=1, center=True).mean()
df['bat_smooth']  = df['battery'].rolling(window=window, min_periods=1, center=True).mean()

# Plot scatter + trendline
fig, ax = plt.subplots(figsize=(11,5))
ax.scatter(df['timestamp_iso'], df['temperature'], s=30, alpha=0.8, label='Temperature (°C)', color='tab:blue')
ax.plot(df['timestamp_iso'], df['temp_smooth'], linestyle='-', linewidth=1.8, color='tab:blue')

ax.scatter(df['timestamp_iso'], df['humidity'], s=30, alpha=0.8, label='Humidity (%)', color='tab:orange')
ax.plot(df['timestamp_iso'], df['hum_smooth'], linestyle='-', linewidth=1.8, color='tab:orange')

ax.scatter(df['timestamp_iso'], df['battery'], s=30, alpha=0.8, label='Battery (%)', color='tab:green')
ax.plot(df['timestamp_iso'], df['bat_smooth'], linestyle='-', linewidth=1.8, color='tab:green')

ax.set_title("Telemetry Trends (scatter + smoothed)")
ax.set_xlabel("Time")
ax.set_ylabel("Value")
ax.grid(axis='y', linestyle='--', alpha=0.4)
ax.legend()

# Format x-axis nicely
ax.xaxis.set_major_locator(mdates.AutoDateLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d %H:%M:%S"))
fig.autofmt_xdate(rotation=30)
plt.tight_layout()

out_path.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(out_path, dpi=180)
plt.close()
print("Saved scatter+trend plot to", out_path)
