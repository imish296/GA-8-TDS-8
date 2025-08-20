import pandas as pd
import matplotlib.pyplot as plt

# Quarterly MRR Growth Data (2024)
data = {
    "Quarter": ["Q1-2024", "Q2-2024", "Q3-2024", "Q4-2024"],
    "MRR_Growth": [7.19, 10.96, 11.41, 13.45]
}
df = pd.DataFrame(data)

# Save dataset
df.to_csv("mrr_growth_2024.csv", index=False)

# Calculate average
industry_target = 15.0
avg = round(df["MRR_Growth"].mean(), 2)
print("Quarterly Data:")
print(df.to_string(index=False))
print(f"Average MRR Growth (2024): {avg}%")
print(f"Industry Target: {industry_target}%")
print(f"Gap to Target: {round(industry_target - avg, 2)} percentage points")

# Plot 1: Trend vs Target
plt.figure()
plt.plot(df["Quarter"], df["MRR_Growth"], marker="o")
plt.axhline(y=industry_target, linestyle="--", color="red", label="Industry Target")
plt.title("Quarterly MRR Growth (2024) vs Industry Target")
plt.xlabel("Quarter")
plt.ylabel("MRR Growth (%)")
plt.legend()
plt.tight_layout()
plt.savefig("mrr_trend_vs_target.png", dpi=160)
plt.close()

# Plot 2: Average vs Target
plt.figure()
plt.bar(["Average (2024)", "Industry Target"], [avg, industry_target], color=["blue","orange"])
plt.title("Average MRR Growth vs Industry Target")
plt.ylabel("MRR Growth (%)")
plt.tight_layout()
plt.savefig("average_vs_target.png", dpi=160)
plt.close()
