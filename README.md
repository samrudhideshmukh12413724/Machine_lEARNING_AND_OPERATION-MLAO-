# MLOps Assignment 6: Containerizing an ML Model using Docker

Train an Iris `RandomForestClassifier` with `scikit-learn`, serve it as a REST API using **FastAPI** and **Uvicorn**, and containerize the application with **Docker**.

## Project Structure

- `train_model.py` — Trains the Iris classifier and saves `model.joblib`
- `app.py` — FastAPI REST API (`GET /`, `POST /predict`)
- `requirements.txt` — Pinned Python dependencies (`scikit-learn==1.7.1`, `fastapi`, `uvicorn`, `joblib`, `numpy`)
- `Dockerfile` — Container build instructions (`python:3.11-slim`)
- `model.joblib` — Serialized model artifact
- `Screenshots/` — Execution and API verification screenshots
- `MLOps_Assignment_6_Docker_Report.docx` — Lab assignment report

## Quick Start

```bash
# 1. Train and serialize the model
python train_model.py

# 2. Build the Docker image
docker build -t iris-ml-api .

# 3. Run the container
docker run -d -p 8000:8000 --name iris-container iris-ml-api
```

Open Swagger UI at `http://127.0.0.1:8000/docs` or test `/predict`:

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
```
