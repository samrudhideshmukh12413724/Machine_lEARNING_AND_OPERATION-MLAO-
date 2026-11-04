
# Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

# Step 1: Load Iris dataset
iris = load_iris()

X = iris.data
y = iris.target

# Step 2: Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 3: Initialize Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Step 4: Train the model
model.fit(X_train, y_train)

# Step 5: Generate predictions
y_pred = model.predict(X_test)

# Step 6: Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("Model Training Completed!")
print("--------------------------")
print("Dataset samples:", len(X))
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Model Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

# Step 7: Save trained model
os.makedirs("artifacts", exist_ok=True)

joblib.dump(
    {
        "model": model,
        "target_names": iris.target_names.tolist(),
        "feature_names": iris.feature_names
    },
    "artifacts/iris_model.pkl"
)

print("\nModel saved successfully!")
print("Location: artifacts/iris_model.pkl")
