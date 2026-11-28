# Assignment 2: Track Machine Learning Experiments Using MLflow

This project implements a Machine Learning classification pipeline on the **Titanic Dataset** and tracks experiments, hyperparameters, evaluation metrics, artifacts, and the best registered model using **MLflow**.

## Project Structure

```text
ASSIGNEMENT2/
├── artifacts/               # Confusion matrices, classification reports, and EDA plots
├── data/
│   ├── Titanic-Dataset.csv  # Raw Titanic dataset (891 rows, 12 columns)
│   └── Titanic-Cleaned.csv  # Preprocessed dataset with engineered features
├── mlruns/                  # MLflow artifact store
├── models/                  # Saved scalers and trained .pkl models
├── screenshots/             # Terminal & MLflow UI screenshots
├── src/
│   ├── EDA.py               # Exploratory Data Analysis script
│   └── train.py             # Data preprocessing, model training, MLflow tracking & registration
├── mlflow.db                # SQLite MLflow tracking & model registry backend
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```

## Setup & Execution

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run training & MLflow experiment tracking**
   ```bash
   python src/train.py
   ```

3. **Launch MLflow UI**
   ```bash
   mlflow ui --backend-store-uri sqlite:///mlflow.db
   ```
   Open `http://127.0.0.1:5000` in your browser to compare runs and view the registered `TitanicBestModel`.

## Model Comparison Results

| Model | Accuracy | Precision | Recall | F1 Score |
| :--- | :---: | :---: | :---: | :---: |
| Logistic Regression | 0.8045 | 0.7833 | 0.6812 | 0.7287 |
| Decision Tree | 0.7598 | 0.7407 | 0.5797 | 0.6504 |
| **Random Forest (Best)** | **0.8101** | **0.8070** | **0.6667** | **0.7302** |

The best-performing model (`Random_Forest`, selected by F1 Score) is automatically registered in the MLflow Model Registry as **`TitanicBestModel`**.
