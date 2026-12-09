import pandas as pd
import matplotlib.pyplot as plt

# Load shipment dataset
file_path = input("Enter Shipment Details CSV file path: ")
df = pd.read_csv(file_path)

# Required columns
required_columns = [
    "Shipment_ID",
    "Product",
    "Quantity_KG",
    "Destination_City",
    "Transport_Mode",
    "Transport_Cost"
]

# Validate columns
for col in required_columns:
    if col not in df.columns:
        raise ValueError(f"Missing column: {col}")

# Generate shipment data quality report
total_records = len(df)

# Count records with missing required values
missing_records = df[required_columns].isna().any(axis=1).sum()

# Remove missing values
df = df.dropna(subset=required_columns).copy()

# Convert numeric columns
numeric_columns = ["Quantity_KG", "Transport_Cost"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Count invalid numeric records
invalid_numeric = df[numeric_columns].isna().any(axis=1).sum()

# Remove invalid numeric values
df = df.dropna(subset=numeric_columns).copy()

# Validate positive shipment values
invalid_rows = df[
    (df["Quantity_KG"] <= 0)
    | (df["Transport_Cost"] < 0)
]

invalid_shipment_count = len(invalid_rows)

# Keep only valid shipment records
df = df[
    (df["Quantity_KG"] > 0)
    & (df["Transport_Cost"] >= 0)
].copy()

# Display data quality report
print("\n--- Shipment Data Quality Report ---")
print("Total Input Records:", total_records)
print("Records with Missing Values:", missing_records)
print("Invalid Numeric Records:", invalid_numeric)
print("Invalid Shipment Records:", invalid_shipment_count)
print("Total Removed Records:", total_records - len(df))
print("Valid Shipment Records:", len(df))
if df.empty:
    raise ValueError("No valid shipment records available for analysis.")
# Display summary
print("Total Shipments:", df["Shipment_ID"].nunique())
print("Total Quantity:", df["Quantity_KG"].sum(), "KG")
print("Total Transport Cost:", df["Transport_Cost"].sum())

# Create visualizations
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Shipments by destination
destination_counts = df["Destination_City"].value_counts()
destination_counts.plot(kind="bar", ax=axes[0])
axes[0].set_title("Shipments by Destination")
axes[0].set_xlabel("Destination")
axes[0].set_ylabel("Number of Shipments")
axes[0].tick_params(axis="x", rotation=45)

# Quantity by product
product_quantity = df.groupby("Product")["Quantity_KG"].sum()
product_quantity.plot(kind="bar", ax=axes[1])
axes[1].set_title("Quantity by Product")
axes[1].set_xlabel("Product")
axes[1].set_ylabel("Quantity (KG)")
axes[1].tick_params(axis="x", rotation=45)

# Shipments by transport mode
mode_counts = df["Transport_Mode"].value_counts()
mode_counts.plot(kind="pie", autopct="%1.1f%%", ax=axes[2])
axes[2].set_title("Shipments by Transport Mode")
axes[2].set_ylabel("")

plt.tight_layout()
plt.show()
