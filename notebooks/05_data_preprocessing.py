
import pandas as pd
from sklearn.model_selection import train_test_split

# 1. Load dataset
df = pd.read_csv("data/Crop_recommendation.csv")

print("DATA PREPROCESSING STARTED!")

# 2. Separate input features (X) and target (y)
X = df.drop("label", axis=1)
y = df["label"]

print("\nInput Features:")
print(X.head())

print("\nTarget Variable:")
print(y.head())

# 3. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 4. Display dataset sizes
print("\nDataset Splitting Results:")

print("Original Dataset:", X.shape)
print("Training Features:", X_train.shape)
print("Testing Features:", X_test.shape)

print("Training Target:", y_train.shape)
print("Testing Target:", y_test.shape)

print("\nDATA PREPROCESSING COMPLETED!")
