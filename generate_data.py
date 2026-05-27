import pandas as pd
import numpy as np

np.random.seed(42)

regions = ["West", "East", "Central", "South"]

rows = 1000

df = pd.DataFrame({
    "customer_id": range(1, rows + 1),
    "region": np.random.choice(regions, rows),
    "monthly_revenue": np.random.normal(5000, 1200, rows).round(2),
    "engagement_score": np.random.randint(40, 100, rows),
    "conversion_rate": np.random.uniform(0.01, 0.25, rows).round(3),
})

df.to_csv("sample_business_data.csv", index=False)

print("Sample dataset created.")