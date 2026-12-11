
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score

# 1. Load dataset
df = pd.read_csv("data/Crop_recommendation.csv")

print("MODEL EVALUATION STARTED!")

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

# 4. Create four models
models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=3000)
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    ),

    "KNN": make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5)
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
}

# 5. Train and evaluate each model
results = []

for name, model in models.items():

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    results.append({
        "Algorithm": name,
        "Accuracy": round(accuracy * 100, 2)
    })

    print("\n", name)
    print("Accuracy:", round(accuracy * 100, 2), "%")

# 6. Create comparison table
results_df = pd.DataFrame(results)

print("\nMODEL COMPARISON:")
print(results_df)

# 7. Identify the best model
best_model = results_df.loc[
    results_df["Accuracy"].idxmax()
]

print("\nBEST PERFORMING MODEL:")
print(best_model)

# 8. Plot accuracy comparison
plt.figure(figsize=(10, 6))

plt.bar(
    results_df["Algorithm"],
    results_df["Accuracy"]
)

plt.title("Machine Learning Model Accuracy Comparison")
plt.xlabel("Algorithms")
plt.ylabel("Accuracy (%)")
plt.ylim(90, 100)
plt.xticks(rotation=20)

plt.tight_layout()
plt.show()

print("\nMODEL EVALUATION COMPLETED!")
