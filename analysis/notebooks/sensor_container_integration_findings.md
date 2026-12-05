# Sensor-Container Integration Findings

## 1. Overview
The integration combines IoT sensor readings with container details to examine sensor conditions by container type and refrigeration status.

- Sensor dataset: 10,000 records and 7 columns
- Container dataset: 100 records and 5 columns
- Combined dataset: 100 containers and 9 columns

## 2. Integration and Data Quality
Sensor readings were grouped by Container_ID to calculate average temperature, humidity, vibration, and the number of readings. The summary was then left-joined with container details using Container_ID.

- Missing container details after merging: 0
- Missing refrigeration status after merging: 0
- Each container has 100 sensor readings in the displayed summary.

## 3. Sensor Metrics by Container Type

| Container Type | Containers | Avg. Temperature (°C) | Avg. Humidity (%) | Avg. Vibration |
|---|---:|---:|---:|---:|
| Insulated_20ft | 34 | 9.46 | 89.89 | 0.30 |
| Reefer_20ft | 38 | 9.69 | 89.76 | 0.30 |
| Reefer_40ft | 28 | 9.99 | 89.81 | 0.30 |

Reefer_40ft containers have the highest average temperature among the three types. Average humidity is similar across container types, and average vibration is approximately 0.30 for all types.

## 4. Sensor Metrics by Refrigeration Status

| Refrigeration Status | Containers | Avg. Temperature (°C) | Avg. Humidity (%) | Avg. Vibration |
|---|---:|---:|---:|---:|
| Intermittent | 5 | 9.66 | 89.67 | 0.31 |
| Operational | 95 | 9.70 | 89.82 | 0.30 |

The intermittent group contains 5 containers, compared with 95 operational containers. Its average vibration is slightly higher; this may be useful for further monitoring.

## 5. Key Findings
1. Sensor and container data were successfully combined for all 100 containers.
2. No missing container details or refrigeration statuses were found after the merge.
3. Each container has 100 sensor readings in the displayed summary.
4. Average temperature ranges from 9.46°C to 9.99°C across container types.
5. The intermittent refrigeration group has a slightly higher average vibration level than the operational group.

## 6. Conclusion
The integration provides a container-level view of sensor conditions alongside container type and refrigeration status. It can support monitoring and help identify groups that may need further investigation. These results describe the available dataset and do not by themselves establish that refrigeration status caused the observed sensor differences.
