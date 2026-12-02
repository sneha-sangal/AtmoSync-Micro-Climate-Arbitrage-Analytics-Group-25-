
# Market Analysis Findings

## 1. Objective

The objective of this analysis is to examine agricultural market prices across different products, cities and dates. It aims to identify price variations and compare prices across cities for the same product and date.

## 2. Dataset Overview

| Description | Count |
|---|---:|
| Total market records | 2,000 |
| Unique dates | 364 |
| Unique products | 5 |
| Unique cities | 12 |
| Missing market prices | 0 |

The dataset contains market price information for five agricultural products across twelve cities.

## 3. Key Findings

### 3.1 Product-wise Average Modal Price

| Product | Average Modal Price (₹/kg) |
|---|---:|
| Avocados | 181.57 |
| Grapes | 94.35 |
| Mangoes | 85.17 |
| Bananas | 31.89 |
| Tomatoes | 28.52 |

Avocados had the highest average modal price, while tomatoes had the lowest.

### 3.2 Variation in Modal Prices

| Product | Difference Between Highest and Lowest Modal Price (₹/kg) |
|---|---:|
| Avocados | 154.06 |
| Grapes | 81.16 |
| Mangoes | 63.19 |
| Tomatoes | 24.64 |
| Bananas | 24.17 |

Avocados showed the widest recorded modal-price range, while bananas showed the smallest range among the five products.

### 3.3 City-wise Price Comparison

Average modal prices differed between cities for the same product.

- **Avocados:** The average price ranged from ₹172.22/kg in Vijayawada to ₹193.95/kg in Nagpur.
- **Bananas:** The average price ranged from ₹29.93/kg in Vijayawada to ₹35.27/kg in Nagpur.

These differences indicate that market prices were not uniform across cities.

### 3.4 Same-day Price Comparison Across Cities

Prices were compared across cities for the same product and date.

- **Total date-product combinations:** 1,212
- **Combinations with prices available in at least two cities:** 522

The largest price gap among the reported comparisons was **₹83.59/kg for avocados on 23 March 2025**, between Vijayawada (₹151.13/kg) and Kolkata (₹234.72/kg).

These comparisons identify price differences that may be examined further with transportation and other cost information.

## 4. Conclusion

The analysis identified variations in agricultural prices across products, cities and dates. Avocados had the highest average modal price and the widest recorded modal-price range. Same-day comparisons across cities also revealed price gaps that may be relevant for further arbitrage analysis.

However, a price gap alone does not confirm a profitable opportunity. Transportation costs and other operational expenses must also be considered.

## 5. Limitations

- The dataset is synthetic and may not fully represent actual market conditions.
- The findings are limited to the products, cities and dates included in the dataset.
- The analysis compares recorded prices; it does not independently verify real-world trading conditions or all associated costs.
