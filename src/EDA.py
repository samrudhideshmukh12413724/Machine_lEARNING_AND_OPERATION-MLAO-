# ==========================================
# Titanic Dataset - Exploratory Data Analysis
# ==========================================

# Import Libraries
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Improve plot style
sns.set(style="whitegrid")

# Load Dataset relative to project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(BASE_DIR, "data", "Titanic-Cleaned.csv"))

# ===============================
# BASIC INFORMATION
# ===============================

print("="*60)
print("First 5 Rows")
print("="*60)
print(df.head())

print("\n")

print("="*60)
print("Shape of Dataset")
print("="*60)
print(df.shape)

print("\n")

print("="*60)
print("Column Names")
print("="*60)
print(df.columns)

print("\n")

print("="*60)
print("Dataset Information")
print("="*60)
print(df.info())

print("\n")

print("="*60)
print("Statistical Summary")
print("="*60)
print(df.describe())

print("\n")

# ===============================
# MISSING VALUES
# ===============================

print("="*60)
print("Missing Values")
print("="*60)
print(df.isnull().sum())

print("\n")

# ===============================
# DUPLICATE RECORDS
# ===============================

print("="*60)
print("Duplicate Rows")
print("="*60)
print(df.duplicated().sum())

print("\n")

# ===============================
# TARGET VARIABLE
# ===============================

print("="*60)
print("Survival Count")
print("="*60)
print(df["Survived"].value_counts())

print("\n")

print("="*60)
print("Survival Percentage")
print("="*60)
print(df["Survived"].value_counts(normalize=True) * 100)

print("\n")

# ===============================
# CATEGORICAL FEATURES
# ===============================

print("="*60)
print("Gender Count")
print("="*60)
print(df["Sex"].value_counts())

print("\n")

print("="*60)
print("Passenger Class Count")
print("="*60)
print(df["Pclass"].value_counts())

print("\n")

print("="*60)
print("Embarked Distribution")
print("="*60)

print("Embarked_Q:")
print(df["Embarked_Q"].value_counts())

print("\nEmbarked_S:")
print(df["Embarked_S"].value_counts())

print("\n")
# ===============================
# NUMERICAL FEATURES
# ===============================

print("="*60)
print("Age Statistics")
print("="*60)
print(df["Age"].describe())

print("\n")

print("="*60)
print("Fare Statistics")
print("="*60)
print(df["Fare"].describe())

print("\n")

# ===============================
# VISUALIZATION
# ===============================

# Survival Count
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Survived")
plt.title("Survival Count")
plt.show()

# Gender Distribution
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Sex")
plt.title("Gender Distribution")
plt.show()

# Passenger Class
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Pclass")
plt.title("Passenger Class Distribution")
plt.show()

# Survival by Gender
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Sex", hue="Survived")
plt.title("Survival by Gender")
plt.show()

# Survival by Passenger Class
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Pclass", hue="Survived")
plt.title("Survival by Passenger Class")
plt.show()

# Age Distribution
plt.figure(figsize=(8,5))
sns.histplot(df["Age"], bins=30, kde=True)
plt.title("Age Distribution")
plt.show()

# Fare Distribution
plt.figure(figsize=(8,5))
sns.histplot(df["Fare"], bins=30, kde=True)
plt.title("Fare Distribution")
plt.show()

# Boxplot for Age
plt.figure(figsize=(7,5))
sns.boxplot(y=df["Age"])
plt.title("Age Boxplot")
plt.show()

# Boxplot for Fare
plt.figure(figsize=(7,5))
sns.boxplot(y=df["Fare"])
plt.title("Fare Boxplot")
plt.show()

# Correlation Heatmap
numeric_df = df.select_dtypes(include=np.number)

plt.figure(figsize=(8,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# Pairplot
sns.pairplot(df[["Survived","Age","Fare","Pclass"]], hue="Survived")
plt.show()

print("="*60)
print("EDA Completed Successfully")
print("="*60)