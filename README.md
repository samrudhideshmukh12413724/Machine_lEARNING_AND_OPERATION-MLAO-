# Iris Classification REST API using FastAPI

## 1. Project Overview

This project implements a REST API using FastAPI to serve predictions from a trained Machine Learning model.

The API accepts Iris flower measurements in JSON format and predicts the flower species along with a confidence score.

The Machine Learning model used is a Random Forest Classifier trained on the Iris dataset from scikit-learn.

---

## 2. Technologies Used

- Python 3.11
- FastAPI
- Pydantic
- Scikit-learn
- NumPy
- Joblib
- Pytest
- HTTPX
- Uvicorn

---

## 3. Project Structure

```text
fastapi-ml-assignment/
│
├── artifacts/
│   └── iris_model.joblib
│
├── tests/
│   ├── conftest.py
│   └── test_api.py
│
├── main.py
├── train_model.py
├── requirements.txt
└── README.md