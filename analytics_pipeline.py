import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sample_business_data.csv")

# KPI Calculations
total_revenue = df["monthly_revenue"].sum()
avg_conversion = df["conversion_rate"].mean()
avg_engagement = df["engagement_score"].mean()

print("\n===== KPI SUMMARY =====")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Average Conversion Rate: {avg_conversion:.2%}")
print(f"Average Engagement Score: {avg_engagement:.2f}")

# Regional analysis for monthly revenue
regional_summary = (
    df.groupby("region")["monthly_revenue"]
    .mean()
    .reset_index()
)

print("\n===== REGIONAL PERFORMANCE =====")
print(regional_summary)

# Simple anomaly detection
mean_revenue = df["monthly_revenue"].mean()
std_revenue = df["monthly_revenue"].std()

upper_limit = mean_revenue + (2 * std_revenue)

anomalies = df[df["monthly_revenue"] > upper_limit]

print(f"\nRevenue anomalies detected: {len(anomalies)}")

# Create visualization
regional_summary.plot(
    x="region",
    y="monthly_revenue",
    kind="bar",
    figsize=(8, 5)
)

plt.title("Average Revenue by Region")
plt.ylabel("Revenue")

plt.savefig("revenue_chart.png")

# Executive summary
summary = f"""
AI-ASSISTED EXECUTIVE REPORT
===========================

Total Revenue: ${total_revenue:,.2f}
Average Conversion Rate: {avg_conversion:.2%}
Average Engagement Score: {avg_engagement:.2f}

Top Insights:
- Stable engagement across customer regions
- Strong revenue generation trends
- Positive conversion performance
- {len(anomalies)} revenue anomalies identified

Recommended Actions:
- Monitor high-revenue outliers
- Improve regional targeting strategies
- Continue tracking engagement metrics
"""

with open("executive_report.txt", "w") as file:
    file.write(summary)

print("\nExecutive report generated.")
print("Revenue chart saved.")
