
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load dataset
df = pd.read_csv("data/Crop_recommendation.csv")

print("DATA VISUALIZATION STARTED!")

# 2. Create a 2x2 layout
fig, axes = plt.subplots(2, 2, figsize=(16, 10))

# Nitrogen box plot
sns.boxplot(data=df, x="label", y="N", ax=axes[0, 0])
axes[0, 0].set_title("Nitrogen Levels Across Different Crops")
axes[0, 0].set_xlabel("Crop")
axes[0, 0].set_ylabel("Nitrogen")
axes[0, 0].tick_params(axis="x", rotation=90)

# Phosphorus box plot
sns.boxplot(data=df, x="label", y="P", ax=axes[0, 1])
axes[0, 1].set_title("Phosphorus Levels Across Different Crops")
axes[0, 1].set_xlabel("Crop")
axes[0, 1].set_ylabel("Phosphorus")
axes[0, 1].tick_params(axis="x", rotation=90)

# Potassium box plot
sns.boxplot(data=df, x="label", y="K", ax=axes[1, 0])
axes[1, 0].set_title("Potassium Levels Across Different Crops")
axes[1, 0].set_xlabel("Crop")
axes[1, 0].set_ylabel("Potassium")
axes[1, 0].tick_params(axis="x", rotation=90)

# Average rainfall bar chart
average_rainfall = df.groupby("label")["rainfall"].mean().sort_values()

average_rainfall.plot(kind="bar", ax=axes[1, 1])
axes[1, 1].set_title("Average Rainfall Required for Each Crop")
axes[1, 1].set_xlabel("Crop")
axes[1, 1].set_ylabel("Average Rainfall")
axes[1, 1].tick_params(axis="x", rotation=90)

plt.tight_layout()
plt.show()

print("\nDATA VISUALIZATION COMPLETED!")
