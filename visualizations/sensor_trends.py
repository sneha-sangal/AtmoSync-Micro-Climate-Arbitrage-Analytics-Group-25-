import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
file_path = input("Enter IoT sensor CSV file path: ")
df = pd.read_csv(file_path)

# Required columns
required_columns = [
    "Timestamp",
    "Temperature_C",
    "Humidity_Percent",
    "Vibration_Level"
]

# Check required columns
for col in required_columns:
    if col not in df.columns:
        raise ValueError(f"Missing column: {col}")

# Prepare and validate data
initial_records = len(df)

# Convert timestamp safely
df["Timestamp"] = pd.to_datetime(
    df["Timestamp"], errors="coerce"
)

# Convert sensor readings into numeric values
sensor_columns = [
    "Temperature_C",
    "Humidity_Percent",
    "Vibration_Level"
]

for col in sensor_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Count records with missing or invalid values
invalid_records = df[required_columns].isna().any(axis=1).sum()

# Remove missing and invalid records
df = df.dropna(subset=required_columns).copy()

# Sort records chronologically
df = df.sort_values("Timestamp")

# Validate humidity readings (0-100%)
invalid_humidity = (
    (df["Humidity_Percent"] < 0)
    | (df["Humidity_Percent"] > 100)
)

invalid_humidity_count = invalid_humidity.sum()

# Keep only valid humidity records
df = df[~invalid_humidity].copy()

# Display data quality report
removed_records = initial_records - len(df)

print("\n--- Sensor Data Quality Report ---")
print("Total Input Records:", initial_records)
print("Missing/Invalid Records:", invalid_records)
print("Invalid Humidity Records:", invalid_humidity_count)
print("Total Removed Records:", removed_records)
print("Valid Sensor Records:", len(df))

# Check if valid records are available
if df.empty:
    raise ValueError("No valid sensor records available for visualization.")

# Create three visualizations
fig, axes = plt.subplots(3, 1, figsize=(12, 12))

# Temperature trend
axes[0].plot(df["Timestamp"], df["Temperature_C"])
axes[0].set_title("Temperature Trend")
axes[0].set_ylabel("Temperature (°C)")
axes[0].grid(True)

# Humidity trend
axes[1].plot(df["Timestamp"], df["Humidity_Percent"])
axes[1].set_title("Humidity Trend")
axes[1].set_ylabel("Humidity (%)")
axes[1].grid(True)

# Vibration trend
axes[2].plot(df["Timestamp"], df["Vibration_Level"])
axes[2].set_title("Vibration Trend")
axes[2].set_ylabel("Vibration Level")
axes[2].set_xlabel("Timestamp")
axes[2].grid(True)

plt.tight_layout()
plt.show()

# Display summary
print("\nSensor Data Summary:")
print(df[sensor_columns].describe())
