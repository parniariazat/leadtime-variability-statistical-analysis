import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
from scipy.stats import linregress

np.random.seed(42)

OUT_DIR = Path("data")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# number of goods
n_skus = 30

data = pd.DataFrame({
    "sku": [f"SKU_{i:03d}" for i in range(1, n_skus + 1)],
    "avg_daily_demand": np.random.randint(20, 120, size=n_skus),
    "lead_time_mean": np.random.randint(5, 20, size=n_skus),
    "lead_time_std": np.random.uniform(0.5, 4.0, size=n_skus)
})

# safty stock
# safety_stock = z * demand * lead_time_std
z = 1.65  # service level 95%

data["safety_stock"] = (
    z * data["avg_daily_demand"] * data["lead_time_std"]
).round(0)

# save
data.to_excel(OUT_DIR / "leadtime_inventory_data.xlsx", index=False)

print("Dataset created.")
print(data.head())









# reading data
df = pd.read_excel("data/leadtime_inventory_data.xlsx")


# 1) Correlation
corr = df["lead_time_std"].corr(df["safety_stock"])
print("\nCorrelation between lead time variability and safety stock:", round(corr, 3))


# 2) Linear regression
x = df["lead_time_std"]
y = df["safety_stock"]

slope, intercept, r_value, p_value, std_err = linregress(x, y)

print("\nRegression results:")
print("Slope:", round(slope, 2))
print("Intercept:", round(intercept, 2))
print("R-squared:", round(r_value**2, 3))
print("p-value:", round(p_value, 5))

# regression line prediction
df["predicted_safety_stock"] = intercept + slope * x


# 3) Scatter plot
plt.figure(figsize=(7, 4.5))
plt.scatter(x, y, label="SKUs")
plt.plot(x, df["predicted_safety_stock"], label="Regression line")

plt.xlabel("Lead Time Variability (std days)")
plt.ylabel("Safety Stock (units)")
plt.title("Lead Time Variability vs Safety Stock")
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("outputs_leadtime_stats.png", dpi=200)
plt.close()

print("\nSaved chart: outputs_leadtime_stats.png")
