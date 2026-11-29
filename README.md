# Machine Learning Model Monitoring Using Prometheus and Grafana

**Assignment 8 — MLOps**  
**Student:** Samrudhi Deshmukh (`samrudhi`)  

---

## Overview

This project implements an end-to-end production monitoring system for a containerized Scikit-learn Iris classification service using FastAPI, Prometheus, and Grafana.

---

## Service Endpoints & Ports

| Service | Host URL | Description |
|---|---|---|
| **FastAPI Swagger UI** | `http://localhost:8001/docs` | Interactive API documentation & test console |
| **FastAPI Metrics** | `http://localhost:8001/metrics` | Prometheus exposition endpoint |
| **Prometheus Web UI** | `http://localhost:9091` | Prometheus TSDB expression browser & target status |
| **Grafana Dashboard** | `http://localhost:3001` | Multi-panel real-time operational monitoring dashboard |

---

## Architecture & Monitoring Telemetry

- **`ml_prediction_requests_total`**: Counter of all incoming prediction requests.
- **`ml_prediction_errors_total`**: Counter of failed requests (HTTP 4xx/5xx).
- **`ml_predictions_total`**: Counter of successful predictions.
- **`ml_prediction_latency_seconds`**: Histogram tracking execution latency across time.
- **`up{job="iris_ml_api"}`**: Target availability probe.

---

## Quickstart

### 1. Build and Start Containers
```powershell
docker-compose up -d --build
```

### 2. Verify Container Status
```powershell
docker ps
```

### 3. Send Sample Traffic
```powershell
# Valid request
Invoke-RestMethod -Uri "http://localhost:8001/predict" -Method Post -ContentType "application/json" -Body '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'

# Schema validation error (HTTP 422)
Invoke-RestMethod -Uri "http://localhost:8001/predict" -Method Post -ContentType "application/json" -Body '{"sepal_length": -1.0, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
```

### 4. View Dashboard in Grafana
Open: `http://localhost:3001/d/iris-ml-monitoring/iris-ml-model-monitoring`

