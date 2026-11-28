# ===============================
# STEP 1 : Import Libraries
# ===============================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import os
# ===============================
# STEP 2 : Load Dataset
# ===============================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dataset_path = os.path.join(BASE_DIR, "data", "Titanic-Dataset.csv")

df = pd.read_csv(dataset_path)

print("Dataset loaded successfully!\n")
# ===============================
# STEP 3 : Understand the Dataset
# ===============================

print("First 5 Rows")
print(df.head())

print("\n")

print("Dataset Information")
print(df.info())

print("\n")

print("Dataset Shape")
print(df.shape)

print("\n")

print("Column Names")
print(df.columns)

print("\n")

print("Statistical Summary")
print(df.describe(include="all"))
# ===============================
# STEP 4 : Data Cleaning
# ===============================

print("\nMissing Values Before Cleaning")
print(df.isnull().sum())

# Fill missing Age values with median
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Embarked values with mode
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Drop unnecessary columns
df.drop(
    columns=[
        "PassengerId",
        "Name",
        "Ticket",
        "Cabin"
    ],
    inplace=True
)

print("\nMissing Values After Cleaning")
print(df.isnull().sum())

print("\nUpdated Dataset Shape")
print(df.shape)

print("\nFirst 5 Rows After Cleaning")
print(df.head())
# ===============================
# STEP 5 : Encoding
# ===============================

# Encode Sex column
df["Sex"] = df["Sex"].map({
    "male": 1,
    "female": 0
})

# One-Hot Encode Embarked
df = pd.get_dummies(
    df,
    columns=["Embarked"],
    drop_first=True
)

print("\nDataset After Encoding\n")
print(df.head())

print("\nColumn Names After Encoding\n")
print(df.columns)

print("\nData Types\n")
print(df.dtypes)
# ===============================
# STEP 6 : Exploratory Data Analysis
# ===============================

print("\nTarget Variable Distribution")
print(df["Survived"].value_counts())

os.makedirs(os.path.join(BASE_DIR, "artifacts"), exist_ok=True)

# Distribution of target
plt.figure(figsize=(5,4))
sns.countplot(data=df, x="Survived")
plt.title("Survival Distribution")
plt.savefig(os.path.join(BASE_DIR, "artifacts", "eda_survival_distribution.png"))
plt.close()

# Gender vs Survival
plt.figure(figsize=(5,4))
sns.countplot(data=df, x="Sex", hue="Survived")
plt.title("Sex vs Survival")
plt.savefig(os.path.join(BASE_DIR, "artifacts", "eda_sex_vs_survival.png"))
plt.close()

# Passenger Class vs Survival
plt.figure(figsize=(5,4))
sns.countplot(data=df, x="Pclass", hue="Survived")
plt.title("Passenger Class vs Survival")
plt.savefig(os.path.join(BASE_DIR, "artifacts", "eda_pclass_vs_survival.png"))
plt.close()

# Age Distribution
plt.figure(figsize=(6,4))
sns.histplot(df["Age"], bins=30, kde=True)
plt.title("Age Distribution")
plt.savefig(os.path.join(BASE_DIR, "artifacts", "eda_age_distribution.png"))
plt.close()

# Correlation Heatmap
plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.savefig(os.path.join(BASE_DIR, "artifacts", "eda_correlation_matrix.png"))
plt.close()
# ===============================
# STEP 7 : Feature Engineering
# ===============================

# Total family members
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

# Passenger travelling alone or not
df["IsAlone"] = (df["FamilySize"] == 1).astype(int)

print("\nDataset After Feature Engineering")
print(df.head())

print("\nColumns")
print(df.columns)
# ===============================
# STEP 8 : Save Processed Dataset
# ===============================

processed_path = os.path.join(BASE_DIR, "data", "Titanic-Cleaned.csv")

df.to_csv(processed_path, index=False)

print("\nProcessed dataset saved successfully!")
print("Saved at:", processed_path)
from sklearn.model_selection import train_test_split

# ===============================
# STEP 9 : Train Test Split
# ===============================

# Features
X = df.drop("Survived", axis=1)

# Target
y = df["Survived"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Set Shape :", X_train.shape)
print("Testing Set Shape  :", X_test.shape)

print("\nTraining Target Distribution")
print(y_train.value_counts())

print("\nTesting Target Distribution")
print(y_test.value_counts())
from sklearn.preprocessing import StandardScaler

# ===============================
# STEP 10 : Feature Scaling
# ===============================

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

scale_columns = ["Age", "Fare", "FamilySize"]

# Convert columns to float first
X_train[scale_columns] = X_train[scale_columns].astype(float)
X_test[scale_columns] = X_test[scale_columns].astype(float)

X_train[scale_columns] = scaler.fit_transform(X_train[scale_columns])
X_test[scale_columns] = scaler.transform(X_test[scale_columns])

print("Feature Scaling Completed Successfully!")

# Save scaler for future use
models_dir = os.path.join(BASE_DIR, "models")
os.makedirs(models_dir, exist_ok=True)
joblib.dump(scaler, os.path.join(models_dir, "scaler.pkl"))
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# ===============================
# STEP 11 : Train Models
# ===============================

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

print("Training Logistic Regression...")
lr_model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

print("Training Decision Tree...")
dt_model = DecisionTreeClassifier(
    max_depth=5,
    random_state=42
)

print("Training Random Forest...")
rf_model = RandomForestClassifier(
    n_estimators=300,
    max_depth=8,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42
)

lr_model.fit(X_train, y_train)
dt_model.fit(X_train, y_train)
rf_model.fit(X_train, y_train)

print("\nAll models trained successfully!")
lr_pred = lr_model.predict(X_test)
dt_pred = dt_model.predict(X_test)
rf_pred = rf_model.predict(X_test)
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

def evaluate_model(name, y_true, pred):

    print("\n==============================")
    print(name)
    print("==============================")

    print("Accuracy :", accuracy_score(y_true, pred))
    print("Precision:", precision_score(y_true, pred))
    print("Recall   :", recall_score(y_true, pred))
    print("F1 Score :", f1_score(y_true, pred))

    print("\nConfusion Matrix")
    print(confusion_matrix(y_true, pred))

    print("\nClassification Report")
    print(classification_report(y_true, pred))


evaluate_model(
    "Logistic Regression",
    y_test,
    lr_pred
)

evaluate_model(
    "Decision Tree",
    y_test,
    dt_pred
)

evaluate_model(
    "Random Forest",
    y_test,
    rf_pred
)
# ===============================
# STEP 12 : MLflow Experiment Tracking
# ===============================

import mlflow
import mlflow.sklearn
import matplotlib.pyplot as plt
import seaborn as sns
import os
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Create folders
models_dir = os.path.join(BASE_DIR, "models")
artifacts_dir = os.path.join(BASE_DIR, "artifacts")
os.makedirs(models_dir, exist_ok=True)
os.makedirs(artifacts_dir, exist_ok=True)

# Set MLflow experiment (uses MLFLOW_TRACKING_URI env var if set)
mlflow.set_experiment("Titanic_Survival_Prediction")


# ==========================================================
# FUNCTION: Track One MLflow Experiment
# ==========================================================

def track_experiment(model_name, model, X_train, y_train, X_test, y_test):

    print("\n========================================")
    print("MLflow Experiment:", model_name)
    print("========================================")

    # Train model
    model.fit(X_train, y_train)

    # Predictions
    predictions = model.predict(X_test)

    # Calculate metrics
    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions)
    recall = recall_score(y_test, predictions)
    f1 = f1_score(y_test, predictions)

    # Start MLflow run
    with mlflow.start_run(run_name=model_name):

        # ---------------- Parameters ----------------

        mlflow.log_param("model", model_name)
        mlflow.log_param("test_size", 0.20)
        mlflow.log_param("random_state", 42)

        # Model-specific parameters
        if model_name == "Logistic_Regression":
            mlflow.log_param("max_iter", 1000)

        elif model_name == "Decision_Tree":
            mlflow.log_param("max_depth", 5)

        elif model_name == "Random_Forest":
            mlflow.log_param("n_estimators", 300)
            mlflow.log_param("max_depth", 8)
            mlflow.log_param("min_samples_split", 5)
            mlflow.log_param("min_samples_leaf", 2)

        # ---------------- Metrics ----------------

        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("precision", precision)
        mlflow.log_metric("recall", recall)
        mlflow.log_metric("f1_score", f1)

        # ---------------- Confusion Matrix ----------------

        cm = confusion_matrix(y_test, predictions)

        cm_path = os.path.join(artifacts_dir, f"{model_name}_confusion_matrix.png")

        plt.figure(figsize=(6, 5))

        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap="Blues"
        )

        plt.xlabel("Predicted")
        plt.ylabel("Actual")
        plt.title(f"{model_name} - Confusion Matrix")

        plt.savefig(cm_path)
        plt.close()

        mlflow.log_artifact(cm_path)

        # ---------------- Classification Report ----------------

        report = classification_report(
            y_test,
            predictions
        )

        report_path = os.path.join(artifacts_dir, f"{model_name}_classification_report.txt")

        with open(report_path, "w") as f:
            f.write(report)

        mlflow.log_artifact(report_path)

        # ---------------- Save Model ----------------

        model_path = os.path.join(models_dir, f"{model_name}.pkl")

        joblib.dump(model, model_path)

        # Log trained model to MLflow
        mlflow.sklearn.log_model(
    model,
    artifact_path="model")
   
        # Log model file as artifact
        mlflow.log_artifact(model_path)

        # ---------------- Log Processed Dataset ----------------

        mlflow.log_artifact(processed_path)

    # Print results
    print("Accuracy :", accuracy)
    print("Precision:", precision)
    print("Recall   :", recall)
    print("F1 Score :", f1)

    return {
        "model": model_name,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1,
        "trained_model": model
    }


# ==========================================================
# RUN 1 : LOGISTIC REGRESSION
# ==========================================================

lr_result = track_experiment(
    "Logistic_Regression",
    lr_model,
    X_train,
    y_train,
    X_test,
    y_test
)


# ==========================================================
# RUN 2 : DECISION TREE
# ==========================================================

dt_result = track_experiment(
    "Decision_Tree",
    dt_model,
    X_train,
    y_train,
    X_test,
    y_test
)


# ==========================================================
# RUN 3 : RANDOM FOREST
# ==========================================================

rf_result = track_experiment(
    "Random_Forest",
    rf_model,
    X_train,
    y_train,
    X_test,
    y_test
)


# ==========================================================
# COMPARE ALL EXPERIMENTS
# ==========================================================

results = [
    lr_result,
    dt_result,
    rf_result
]

results_df = pd.DataFrame(results)

print("\n========================================")
print("MLflow Experiment Comparison")
print("========================================")

print(
    results_df[
        [
            "model",
            "accuracy",
            "precision",
            "recall",
            "f1_score"
        ]
    ]
)


# ==========================================================
# SELECT BEST MODEL
# ==========================================================

best_result = max(
    results,
    key=lambda x: x["f1_score"]
)

best_model = best_result["trained_model"]
best_model_name = best_result["model"]

print("\n========================================")
print("BEST MODEL")
print("========================================")

print("Best Model :", best_model_name)
print("F1 Score   :", best_result["f1_score"])
print("Accuracy   :", best_result["accuracy"])


# ==========================================================
# REGISTER BEST MODEL
# ==========================================================

# Start a separate run for model registration
with mlflow.start_run(run_name="Best_Model_Registration"):

    mlflow.log_param(
        "selected_model",
        best_model_name
    )

    mlflow.log_metric(
        "best_accuracy",
        best_result["accuracy"]
    )

    mlflow.log_metric(
        "best_precision",
        best_result["precision"]
    )

    mlflow.log_metric(
        "best_recall",
        best_result["recall"]
    )

    mlflow.log_metric(
        "best_f1_score",
        best_result["f1_score"]
    )

    registered_model = mlflow.sklearn.log_model(
    best_model,
    artifact_path="best_model",
    registered_model_name="TitanicBestModel"
)
print("\n========================================")
print("MLflow Tracking Completed Successfully!")
print("========================================")

print("Best model registered as: TitanicBestModel")
