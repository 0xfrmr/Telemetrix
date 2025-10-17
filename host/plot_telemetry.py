import pandas as pd
import matplotlib.pyplot as plt

log_path = "host/telemetry_log.csv"
df = pd.read_csv(log_path)

plt.figure(figsize=(8,4))
plt.plot(df["timestamp_iso"], df["temperature"], label="Temperature (°C)")
plt.plot(df["timestamp_iso"], df["humidity"], label="Humidity (%)")
plt.plot(df["timestamp_iso"], df["battery"], label="Battery (%)")

plt.legend()
plt.title("Telemetry Trends")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("telemetry_plot.png")
