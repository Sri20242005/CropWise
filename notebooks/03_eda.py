
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset
df = pd.read_csv("data/Crop_recommendation.csv")

print("EXPLORATORY DATA ANALYSIS STARTED!")

# 2. Statistical analysis
print("\n1. Statistical Summary:")
print(df.describe())

# 3. Crop distribution
print("\n2. Crop Distribution:")
print(df["label"].value_counts())

# 4. Average values for each crop
print("\n3. Average Feature Values for Each Crop:")
print(df.groupby("label").mean(numeric_only=True).round(2))

# 5. Create a 2x2 layout
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Nitrogen distribution
sns.histplot(df["N"], bins=20, kde=True, ax=axes[0, 0])
axes[0, 0].set_title("Distribution of Nitrogen")
axes[0, 0].set_xlabel("Nitrogen")
axes[0, 0].set_ylabel("Frequency")

# Temperature distribution
sns.histplot(df["temperature"], bins=20, kde=True, ax=axes[0, 1])
axes[0, 1].set_title("Distribution of Temperature")
axes[0, 1].set_xlabel("Temperature")
axes[0, 1].set_ylabel("Frequency")

# Rainfall distribution
sns.histplot(df["rainfall"], bins=20, kde=True, ax=axes[1, 0])
axes[1, 0].set_title("Distribution of Rainfall")
axes[1, 0].set_xlabel("Rainfall")
axes[1, 0].set_ylabel("Frequency")

# Correlation heatmap
correlation = df.drop("label", axis=1).corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm",
            fmt=".2f", ax=axes[1, 1])
axes[1, 1].set_title("Correlation Heatmap")

plt.tight_layout()
plt.show()

print("\nEDA COMPLETED!")
