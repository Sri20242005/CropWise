
import pandas as pd
import joblib
import os

from sklearn.ensemble import RandomForestClassifier

# 1. Load dataset
df = pd.read_csv("data/Crop_recommendation.csv")

print("MODEL SAVING STARTED!")

# 2. Separate input features and target
X = df.drop("label", axis=1)
y = df["label"]

# 3. Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# 4. Train model using the full dataset
model.fit(X, y)

# 5. Create models folder if it does not exist
os.makedirs("models", exist_ok=True)

# 6. Save the trained model
joblib.dump(model, "models/crop_recommendation_model.pkl")

print("\nMODEL SAVED SUCCESSFULLY!")
print("Location: models/crop_recommendation_model.pkl")

print("\nMODEL SAVING COMPLETED!")
