#  AtmoSync: Micro-Climate Arbitrage Analytics (Group 25)

## Project Overview
AtmoSync analyzes micro-climate conditions, IoT sensor readings, market prices, and route/shipment logistics to identify profitable arbitrage opportunities and optimize transport margins.

## Team Workflow & Key Findings
- **Data Cleaning & Preprocessing:** Standardized raw data into 5 clean core datasets (`Container_Details`, `IoT_Sensor_Data`, `Market_Prices`, `Route_Details`, `Shipment_Details`).
- **Exploratory Data Analysis (EDA):** Evaluated **522 total price comparison records** and **212 complete shipment records** with transport cost data, identifying **193 positive-margin** and **19 negative-margin** opportunities.
- **Data Visualization:** Created 12 analytical charts covering price arbitrage, route scenarios, container capacity, and sensor trends.
- **Dashboard & Documentation (Weeks 3–4):** Building an interactive Power BI dashboard from the 7 analytical datasets and compiling complete project documentation.

## Dataset Dictionary

All visualizations and KPI calculations in the Power BI dashboard are powered by seven cleaned and processed CSV datasets:

| Dataset File | Description | Key Fields Used |
| :--- | :--- | :--- |
| `arbitrage_all_opportunities.csv` | Core shipment dataset detailing cross-city arbitrage opportunities and profitability metrics. | `Shipment_ID`, `Origin_City`, `Destination_City`, `Product`, `Transport_Cost`, `Gross_Margin`, `Price_Gap` |
| `city_product_prices.csv` | Market price benchmarks across origin and destination hubs for perishable commodities. | `City`, `Product`, `Current_Price`, `Benchmark_Price`, `Price_Spread` |
| `sensor_container_combined.csv` | Combined IoT micro-climate telemetry tracking real-time environmental conditions inside containers. | `Container_ID`, `Average_Temp`, `Average_Humidity`, `Average_Vibration`, `Refrigeration_Status` |
| `container_capacity_summary.csv` | Fleet-level breakdown of container types, total counts, and load capacities. | `Container_Type`, `Total_Containers`, `Average_Capacity` |
| `shipment_analysis_detail.csv` | Granular transit logs capturing shipment volume, duration, and delivery performance. | `Shipment_ID`, `Quantity_KG`, `Transit_Hours`, `Transport_Mode` |
| `route_cost_scenarios.csv` | Comparative cost models evaluating alternative rerouting paths and transport modes. | `Origin_City`, `Destination_City`, `Transport_Mode`, `Transport_Cost` |
| `same_day_price_comparison.csv` | Daily high-low market price spread tracker used to validate time-sensitive rerouting decisions. | `Date`, `Product`, `Highest_Price`, `Lowest_Price` |
- `arbitrage_all_opportunities.csv`
- `city_product_prices.csv`
- `container_capacity_summary.csv`
- `route_cost_scenarios.csv`
- `same_day_price_comparison.csv`
- `sensor_container_combined.csv`
- `shipment_analysis_data.csv`

## KPI Calculation Formulas & Business Logic

To maintain consistency between the processed datasets and Power BI visuals, the following business definitions are applied across the dashboard:

* **Potential Price Gap (₹/KG):** Measures the unit market price spread between the destination hub and origin market (`Destination_Price - Origin_Price`, averaging **₹12.32/KG** across tracked corridors).
* **Estimated Gross Margin (₹/KG):** Represents average net profitability per kilogram after deducting logistics expenses (**₹11.61/KG** average gross margin against an average transport cost of **₹1.85/KG**).
* **Total Shipments Tracked:** Count of **500** unique validated transit records across the five monitored agricultural commodities (**Avocados, Bananas, Grapes, Mangoes, and Tomatoes**).
* **Spoilage Risk Threshold:** Flags containers exceeding safe temperature or humidity tolerances during transit for immediate secondary-market rerouting.

## Dashboard User Guide & Interactive Navigation

To explore the three-page **AtmoSync Power BI** reporting suite effectively, stakeholders can follow this navigation workflow:

* **Page 1 — Arbitrage Overview:** Use the **Destination City** and **Product** slicers to filter total unique shipments (**500**), average price spread (**₹12.32/KG**), average transport cost (**₹1.85/KG**), and average gross margin (**₹11.61/KG**) across active supply corridors.
* **Page 2 — Container Telemetry & Spoilage Risk:** Click individual branches inside the 4-level **Decomposition Tree** (`Refrigeration_Status` → `Container_Type` → `Container_ID` → `Sensor_ID`) to isolate high-temperature or elevated-vibration containers.
* **Page 3 — Route Optimization & Cost Scenarios:** Cross-filter the five tracked commodities (**Avocados, Bananas, Grapes, Mangoes, and Tomatoes**) on the **Bengaluru Price Funnel** and **Same-Day Price Spread Area Chart** alongside the **Multi-Mode Scatter Plot** to evaluate optimal rerouting modes (`Rail_Reefer`, `Refrigerated_Truck`, `Insulated_Truck`).


## Business Recommendations & Action Plan

Based on cross-page findings from the AtmoSync Power BI dashboard, three actionable supply-chain interventions are recommended:

* **Prioritize High-Margin Rerouting Corridors:** Focus dynamic secondary-market rerouting on high-spread commodities among the five tracked crops (**Avocados**, **Bananas**, **Grapes**, **Mangoes**, and **Tomatoes**)—led by **Avocados** (`₹172.81/KG` in Bengaluru)—toward top-margin hubs like **Nagpur** and **Bengaluru**.
* **Enforce Proactive Reefer_40ft Thermal Alerts:** Deploy automated threshold alerts on **Reefer_40ft** containers (averaging **9.97°C**, with sensor peaks up to **14.00°C**) to trigger early diversion before transit spoilage occurs.
* **Optimize Transport Mode Selection by Urgency:** Shift bulk shipments up to **5,000 KG** with longer transit windows onto **Rail_Reefer** to maintain low unit freight costs (averaging **₹1.85/KG** fleet-wide) while reserving **Refrigerated_Truck** capacity for time-critical perishable batches.

## Future Enhancements & Real-Time Integration Scope

To evolve this analytical dashboard into a live production decision-support system, future iterations can incorporate:

* **Direct Live Warehouse Streaming:** Connect Power BI via **DirectQuery** to **Snowflake** or **Apache Kafka** streams so container telemetry (`Average_Temperature`, `Average_Humidity`, `Average_Vibration`) refreshes automatically without manual CSV exports.
* **Automated Spoilage Risk Scoring:** Integrate a predictive machine-learning risk score directly into the dataset to estimate remaining shelf-life hours per shipment.
* **Dynamic Profit-Alert Triggers:** Configure **Power Automate** alerts on KPI cards to notify logistics operators immediately whenever estimated net rerouting gross margin exceeds the **₹11.61/KG** fleet benchmark.

