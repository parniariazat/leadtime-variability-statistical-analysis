# Statistical Analysis of Lead Time Variability and Safety Stock

## Project Overview
This project analyzes the relationship between lead time variability and safety stock levels using basic statistical methods.

The objective was to determine whether higher uncertainty in delivery times leads to higher required safety stock.

---

## Dataset
The dataset includes 30 SKUs with the following variables:

- Average daily demand
- Mean lead time
- Lead time standard deviation
- Safety stock (calculated)

Safety stock was estimated using:

```
Safety Stock = z × Average Demand × Lead Time Std
```

Where z = 1.65 (≈95% service level).

---

## Methodology

### 1. Correlation Analysis
Correlation between lead time variability and safety stock:

**Correlation:** 0.663  
This indicates a moderately strong positive relationship.

---

### 2. Linear Regression
Model:

```
Safety Stock = a + b × Lead Time Variability
```

Results:
- Slope: 100.78
- Intercept: 27.06
- R²: 0.44
- p-value: < 0.001

Interpretation:
Lead time variability has a statistically significant impact on safety stock.

---

## Visualization
A scatter plot with a regression line shows the relationship between lead time variability and safety stock.

---

## Tools Used
- Python
- pandas
- numpy
- matplotlib
- scipy

---

## Project Structure
```
leadtime_stats_project/
│
├── data/
│   └── leadtime_inventory_data.xlsx
│
├── outputs_leadtime_stats.png
├── leadtime_stats_project.py
├── leadtime_report.pdf
└── README.md
```

---

## Key Insight
Reducing lead time variability can significantly reduce safety stock requirements and overall inventory levels.

---

## Author
Parnia Riazat
