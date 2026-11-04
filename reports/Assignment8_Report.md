# Assignment 8: Machine Learning Model Monitoring Using Prometheus and Grafana

**Author:** Samrudhi Deshmukh  
**Date:** November 2026  
**Course:** MLOps  

---

## 1. Executive Summary & Objective

In production machine learning systems, deploying a model artifact is only the initial stage of the operational lifecycle. Once an ML model is exposed via an API, ongoing observability is essential to monitor operational health, inference latency, request volume, error rates, and resource utilization. 

The objective of this assignment is to design, deploy, and monitor an end-to-end containerized Machine Learning prediction service using **FastAPI**, **Scikit-learn**, **Prometheus**, and **Grafana**, fully orchestrated via **Docker Compose**.

Key objectives achieved:
- Trained and evaluated a multi-class classification model on the Iris dataset.
- Exposed a RESTful inference API (`/predict`), a service liveness probe (`/health`), and a metrics exposition endpoint (`/metrics`) using FastAPI.
- Implemented real-time telemetry instrumentation with the Prometheus Python client (Counters and Histograms).
- Configured dynamic Prometheus scraping with a 5-second collection interval.
- Built a multi-panel Grafana monitoring dashboard tracking throughput, error rates, latency distributions (Average and P95), and target reachability.
- Validated telemetry responsiveness through simulated traffic patterns including both valid feature vectors and schema-violating edge cases (HTTP 422).

---

## 2. System Architecture

The following diagram illustrates the observability architecture implemented across isolated Docker containers:

```
+-------------------------------------------------------------------------+
|                              Host Environment                           |
|                                                                         |
|  +-------------------+       +-------------------+                      |
|  |   Client / Test   | ----> |   Iris ML API     | (Port 8001:8000)     |
|  |     Traffic       |       |    (FastAPI)      |                      |
|  +-------------------+       +-------------------+                      |
|                                        |                                |
|                               /metrics | (Scrape every 5s)              |
|                                        v                                |
|                              +-------------------+                      |
|                              |    Prometheus     | (Port 9091:9090)     |
|                              |    Time Series    |                      |
|                              +-------------------+                      |
|                                        |                                |
|                                 PromQL | (Query every 5s)               |
|                                        v                                |
|                              +-------------------+                      |
|                              |      Grafana      | (Port 3001:3000)     |
|                              |     Dashboard     |                      |
|                              +-------------------+                      |
+-------------------------------------------------------------------------+
```

### Network and Port Segregation
To prevent conflicts with existing enterprise/academic services (such as RAGOps running on default ports 8000, 9090, 3000), Assignment 8 was isolated on dedicated host port mappings:
- **FastAPI Model Service:** `http://localhost:8001` (Internal: `8000`)
- **Prometheus TSDB:** `http://localhost:9091` (Internal: `9090`)
- **Grafana Visualization Platform:** `http://localhost:3001` (Internal: `3000`)

---

## 3. Machine Learning Model Training

The predictive engine uses a `RandomForestClassifier` trained on Fisher's Iris flower dataset.

- **Source Code:** `app/train_model.py`
- **Features (4):** Sepal length, Sepal width, Petal length, Petal width (all continuous in cm)
- **Target (3 classes):** `setosa`, `versicolor`, `virginica`
- **Hyperparameters:** `n_estimators=100`, `random_state=42`
- **Model Artifact:** `artifacts/iris_model.pkl` (containing the trained estimator, target label mappings, and feature schema).

---

## 4. FastAPI Telemetry & Metrics Instrumentation

The application exposes the prediction endpoint alongside an operational metrics endpoint. Custom telemetry was instrumented using the official `prometheus_client` library.

### Custom Metrics Registry

1. **`ml_prediction_requests_total` (Counter)**  
   Tracks the total cumulative number of prediction requests received by the API.
2. **`ml_prediction_errors_total` (Counter)**  
   Tracks the total number of failed prediction attempts (HTTP 4xx validation failures or 5xx unhandled exceptions).
3. **`ml_prediction_latency_seconds` (Histogram)**  
   Measures the end-to-end execution time of prediction requests across configured exponential buckets.
4. **`ml_predictions_total` (Counter)**  
   Tracks the total count of valid, successfully inferred predictions.

### Middleware Telemetry Capture
A custom ASGI middleware captures HTTP-level anomalies and measures execution duration using high-precision timers (`time.perf_counter()`):

```python
@app.middleware("http")
async def monitor_prediction_requests(request: Request, call_next):
    if request.url.path == "/predict" and request.method == "POST":
        REQUEST_COUNT.inc()
        start_time = time.perf_counter()
        try:
            response = await call_next(request)
            if response.status_code >= 400:
                ERROR_COUNT.inc()
            return response
        except Exception:
            ERROR_COUNT.inc()
            raise
        finally:
            elapsed_time = time.perf_counter() - start_time
            PREDICTION_LATENCY.observe(elapsed_time)
    return await call_next(request)
```

Input schemas are strictly validated via Pydantic (`sepal_length: float = Field(gt=0)`). Any non-positive or malformed input immediately triggers an **HTTP 422 Unprocessable Entity** response, accurately incrementing the error counter.

---

## 5. Prometheus Scrape Configuration

Prometheus was configured via `prometheus/prometheus.yml` to automatically scrape the FastAPI container over the shared Docker bridge network:

```yaml
global:
  scrape_interval: 5s

scrape_configs:
  - job_name: "iris_ml_api"
    metrics_path: "/metrics"
    static_configs:
      - targets: ["ml_api:8000"]
```

---

## 6. Grafana Dashboard Design & PromQL Queries

A specialized production monitoring dashboard was configured with 6 primary operational panels:

### Panel 1: Total Prediction Requests
- **Visualization:** Stat Panel
- **PromQL:**
  ```promql
  ml_prediction_requests_total
  ```
- **Description:** Cumulative count of all prediction invocations received by the service since container start.

### Panel 2: Prediction Request Rate
- **Visualization:** Stat Panel
- **Unit:** Requests per second (`reqps`)
- **PromQL:**
  ```promql
  sum(rate(ml_prediction_requests_total[5m]))
  ```
- **Description:** Per-second request arrival rate calculated over a 5-minute sliding rate window.

### Panel 3: Prediction Error Rate
- **Visualization:** Gauge
- **Unit:** Percent (0.0 to 1.0 / 0–100%)
- **PromQL:**
  ```promql
  sum(rate(ml_prediction_errors_total[5m])) / clamp_min(sum(rate(ml_prediction_requests_total[5m])), 1e-9)
  ```
- **Description:** Real-time ratio of failed requests relative to total traffic, protected against zero-division errors using `clamp_min`.

### Panel 4: Iris API Availability
- **Visualization:** Stat Panel (Threshold: 1 = UP, 0 = DOWN)
- **PromQL:**
  ```promql
  up{job="iris_ml_api"}
  ```
- **Description:** Binary liveness indicator reflecting whether Prometheus was able to successfully scrape the FastAPI `/metrics` target on the latest interval.

### Panel 5: Average Prediction Latency
- **Visualization:** Time Series
- **Unit:** Seconds (`s`)
- **PromQL:**
  ```promql
  sum(rate(ml_prediction_latency_seconds_sum[5m])) / sum(rate(ml_prediction_latency_seconds_count[5m]))
  ```
- **Description:** Weighted arithmetic mean of request processing duration across recent traffic.

### Panel 6: P95 Prediction Latency
- **Visualization:** Time Series
- **Unit:** Seconds (`s`)
- **PromQL:**
  ```promql
  histogram_quantile(0.95, sum by (le) (rate(ml_prediction_latency_seconds_bucket[5m])))
  ```
- **Description:** The 95th percentile latency threshold below which 95% of inference requests complete, providing visibility into tail latency and potential bottleneck spikes.

---

## 7. Testing, Verification, and Observations

### Experimental Verification
Traffic was dispatched against the deployed endpoint to verify dynamic telemetry response:

1. **Valid Inference Requests:**
   - Input: `{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}` $\rightarrow$ Response: `{"prediction": "setosa"}`
   - Input: `{"sepal_length": 6.7, "sepal_width": 3.0, "petal_length": 5.2, "petal_width": 2.3}` $\rightarrow$ Response: `{"prediction": "virginica"}`
   - Input: `{"sepal_length": 5.9, "sepal_width": 3.0, "petal_length": 4.2, "petal_width": 1.5}` $\rightarrow$ Response: `{"prediction": "versicolor"}`

2. **Schema Violation Test:**
   - Input: `{"sepal_length": -5.0, ...}`
   - Expected Response: **HTTP 422 Unprocessable Entity**
   - Result: Request blocked by Pydantic; `ml_prediction_errors_total` incremented by 1.

### Recorded Prometheus Metrics
- `ml_predictions_total`: **3**
- `ml_prediction_errors_total`: **1**
- `up{job="iris_ml_api"}`: **1**
- Average Latency: `< 15ms`

---

## 8. Limitations & Future Work

1. **Operational vs. Statistical Monitoring:**  
   The current setup tracks operational telemetry (throughput, errors, latency). It does not detect statistical concept drift or feature distribution shift, which requires logging unlabelled production feature distributions against baseline reference distributions (e.g., via Evidently AI or Whylogs).
2. **Persistence Across Restarts:**  
   Prometheus counters reset upon container recreation unless persistent volume storage and remote-write storage tiers are attached.
3. **Alerting:**  
   Alertmanager rules can be integrated to trigger webhooks or Slack notifications when error rates exceed 5% over a 5-minute rolling window.
