
import pandas as pd

# 1. Load the dataset
df = pd.read_csv("data/Crop_recommendation.csv")

print("DATA QUALITY CHECK STARTED!")

# 2. Check unique crop categories
print("\n1. Unique Crop Categories:")
print(df["label"].unique())

print("\nTotal Number of Crops:")
print(df["label"].nunique())

# 3. Count records for each crop
print("\n2. Records for Each Crop:")
print(df["label"].value_counts().sort_index())

# 4. Check minimum and maximum values
print("\n3. Minimum Values:")
print(df.min(numeric_only=True))

print("\nMaximum Values:")
print(df.max(numeric_only=True))

# 5. Check for invalid or negative values
print("\n4. Negative Values:")
print((df.select_dtypes(include="number") < 0).sum())

# 6. Separate input features and target
X = df.drop("label", axis=1)
y = df["label"]

print("\n5. Input Features:")
print(X.columns.tolist())

print("\nTarget Variable:")
print(y.name)

print("\nNumber of Input Features:", X.shape[1])

# 7. Check dataset balance
crop_counts = y.value_counts()

print("\n6. Dataset Balance:")
print("Minimum records per crop:", crop_counts.min())
print("Maximum records per crop:", crop_counts.max())

if crop_counts.nunique() == 1:
    print("Dataset is perfectly balanced.")
else:
    print("Dataset is imbalanced.")

print("\nDATA QUALITY CHECK COMPLETED!")
