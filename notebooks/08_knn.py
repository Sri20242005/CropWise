
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, classification_report

# 1. Load dataset
df = pd.read_csv("data/Crop_recommendation.csv")

print("KNN MODEL STARTED!")

# 2. Separate input features and target
X = df.drop("label", axis=1)
y = df["label"]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 4. Create KNN model with feature scaling
model = make_pipeline(
    StandardScaler(),
    KNeighborsClassifier(n_neighbors=5)
)

# 5. Train the model
model.fit(X_train, y_train)

print("\nMODEL TRAINING COMPLETED!")

# 6. Predict using testing data
y_pred = model.predict(X_test)

# 7. Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nMODEL ACCURACY:")
print("Accuracy:", round(accuracy * 100, 2), "%")

# 8. Display classification report
print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred))

print("\nKNN COMPLETED!")
