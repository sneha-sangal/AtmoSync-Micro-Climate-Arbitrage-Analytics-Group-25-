
# Route Analysis Findings

## 1. Objective

The objective of route analysis is to examine transportation routes between cities, compare route distances and estimated travel times, and analyse the estimated transportation costs associated with each route.

## 2. Dataset Overview

The route dataset contains **60 records** and includes origin city, destination city, route distance, estimated travel time and transportation cost per kilometre.

| Measure | Value |
|---|---:|
| Total routes | 60 |
| Average route distance | 700.17 km |
| Average estimated travel time | 16.52 hours |
| Average transport cost per km | ₹25.04 |
| Shortest route distance | 135 km |
| Longest route distance | 1,670 km |
| Minimum estimated travel time | 4.7 hours |
| Maximum estimated travel time | 34.6 hours |

## 3. Key Findings

### 3.1 Longest Routes

The longest routes identified in the dataset were:

| Route | Distance | Estimated Travel Time |
|---|---:|---:|
| Chennai to Kolkata | 1,670 km | 32.8 hours |
| Kolkata to Chennai | 1,670 km | 32.8 hours |
| Kolkata to Delhi | 1,530 km | 34.6 hours |
| Delhi to Kolkata | 1,530 km | 34.6 hours |

Chennai–Kolkata and Kolkata–Chennai were the longest routes by distance. Kolkata–Delhi and Delhi–Kolkata had the highest estimated travel time of 34.6 hours.

### 3.2 Shortest Routes

The shortest routes identified were:

| Route | Distance | Estimated Travel Time |
|---|---:|---:|
| Tirupati to Chennai | 135 km | 4.7 hours |
| Chennai to Tirupati | 135 km | 4.7 hours |
| Pune to Mumbai | 150 km | 6.2 hours |
| Mumbai to Pune | 150 km | 6.2 hours |

Tirupati–Chennai and Chennai–Tirupati were the shortest routes in the dataset, with an estimated travel time of 4.7 hours.

### 3.3 Route-wise Transportation Cost

Transportation costs were examined using route distance and the estimated cost per kilometre.

The highest estimated route cost shown in the route-wise cost output was **₹49,882.90** for the Chennai–Kolkata and Kolkata–Chennai routes. Each route covers 1,670 km, with an estimated transportation cost of ₹29.87 per kilometre.

This indicates that longer routes can result in higher total transportation costs. The estimated cost is based on the dataset’s cost-per-kilometre values.

### 3.4 Distance and Travel Time

The analysis compared route distance with estimated travel time. In general, longer routes tend to require more travel time, although the estimated time also varies by route.

For example, the 1,670 km Chennai–Kolkata route has an estimated travel time of 32.8 hours, while the 135 km Tirupati–Chennai route has an estimated travel time of 4.7 hours.

### 3.5 Example Route

The Hyderabad–Nagpur route covers **500 km** and has an estimated travel time of **13.7 hours**. Its recorded transportation cost is **₹29.60 per kilometre**, giving an estimated route cost of **₹14,800**.

This example shows how route distance, travel time and transportation cost can be considered together when evaluating a shipment route.

## 4. Conclusion

The route analysis identified differences in distance, estimated travel time and transportation cost across the 60 routes. Chennai–Kolkata was the longest route by distance, while Tirupati–Chennai was the shortest. The analysis also showed that estimated total transportation costs increase with route distance and depend on the recorded cost per kilometre.

These findings can support shipment planning and help assess transportation costs when evaluating potential arbitrage opportunities.

## 5. Limitations

- The route information and transportation costs are based on the available project dataset and may not reflect actual road conditions or current transport rates.
- Estimated travel times may vary due to traffic, weather, road conditions and other factors.
- The estimated route cost does not necessarily include every operational expense, such as loading, unloading, storage or handling.
- The findings should be treated as estimates and not as confirmed real-world transportation costs.
