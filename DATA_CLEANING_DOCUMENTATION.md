# AtmoSync – Data Collection and Cleaning Documentation

## 1. Project Overview

AtmoSync is a Data Analytics project that uses sensor readings, shipment details, market prices, container information, and transportation routes.

All datasets used in this project are synthetic data created for educational purposes.

## 2. Data Collection

Five datasets were collected and organized for the project.

| Dataset           | Records |
| ----------------- | ------: |
| IoT Sensor Data   |  10,012 |
| Shipment Details  |     500 |
| Market Prices     |   2,005 |
| Container Details |     100 |
| Route Details     |      60 |

## 3. Tools Used

- Python
- Pandas
- Google Colab

## 4. Data Cleaning Process

### IoT Sensor Data

- Checked missing values and duplicates.
- Removed duplicate records.
- Filled missing sensor readings using median values.
- Converted timestamps into datetime format.
- Sorted readings by sensor ID and timestamp.

### Market Prices

- Checked missing values and duplicates.
- Removed duplicate records.
- Filled missing prices using city and product-based median values.
- Checked minimum, modal, and maximum price values.
- Converted date into datetime format.

### Container Details

- Checked duplicate container and sensor IDs.
- Checked missing values.
- Verified container capacity and sensor information.

### Route Details

- Checked missing values and duplicates.
- Verified route IDs and locations.
- Checked distance and transportation cost values.

### Shipment Details

- Checked shipment IDs.
- Verified container IDs.
- Checked shipment quantity and container capacity.
- Checked dispatch and arrival dates.

## 5. Data Validation and Export

- Checked dataset records and data consistency.
- Verified relationships between datasets.
- Saved processed datasets separately in the `Cleaned_Datasets` folder.
- Used Python validation checks to verify the datasets.

## 6. Conclusion

Data collection and data cleaning were completed as the initial stages of the AtmoSync project. The prepared datasets are ready for the next stages of data analysis and visualization.

**Project:** AtmoSync – Micro-Climate Arbitrage Analytics








                                   THANK YOU 
