from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).parent / "arbitrage_all_opportunities.csv"

REQUIRED_COLUMNS = [
    "Date",
    "Product",
    "Lowest_Price_City",
    "Lowest_Price",
    "Highest_Price_City",
    "Highest_Price",
    "Potential_Price_Gap",
    "Average_Transport_Cost_Per_KG",
    "Estimated_Gross_Margin_Per_KG",
]

def main():
    if not DATA_FILE.exists():
        print(f"ERROR: CSV file not found: {DATA_FILE}")
        return

    df = pd.read_csv(DATA_FILE)

    print("Arbitrage Data Validation")
    print("-" * 35)
    print(f"Total rows: {len(df)}")

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        print("ERROR: Missing columns:", missing_columns)
        return

    print("Required columns: OK")

   missing_margin_data = df[
        df[
            [
                "Potential_Price_Gap",
                "Average_Transport_Cost_Per_KG",
                "Estimated_Gross_Margin_Per_KG",
            ]
        ].isna().any(axis=1)
    ]

    available_margin_data = df.dropna(
        subset=[
            "Potential_Price_Gap",
            "Average_Transport_Cost_Per_KG",
            "Estimated_Gross_Margin_Per_KG",
        ]
    )

    print(f"Rows without complete margin data: {len(missing_margin_data)}")
    print(f"Rows with margin data: {len(available_margin_data)}")

    expected_margin = (
        available_margin_data["Potential_Price_Gap"]
        - available_margin_data["Average_Transport_Cost_Per_KG"]
    )

    difference = (
        expected_margin
        - available_margin_data["Estimated_Gross_Margin_Per_KG"]
    ).abs()

    inconsistent_rows = difference[difference > 0.01]

    print(f"Margin calculation mismatches: {len(inconsistent_rows)}")

    if len(inconsistent_rows) == 0:
        print("Margin calculation check: OK")
    else:
        print("WARNING: Some margin values do not match the expected calculation.")

    print("\nValidation completed.")

if __name__ == "__main__":
    main()
