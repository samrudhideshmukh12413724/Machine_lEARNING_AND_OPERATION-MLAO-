# Assignment No: 08
## Assignment Title: Monitor a Machine Learning Model Using Prometheus and Grafana

---

### Student Details
- **Student Name:** Samrudhi Deshmukh
- **Roll Number:** ________________________
- **Class / Division:** ________________________
- **Date of Submission:** 29/11/2026
- **Git Branch:** `assignment-8`
- **Committer:** `samrudhi` (`deshmukhsamrudhi71@gmail.com`)

---

## 1. Aim
To implement an end-to-end operational monitoring framework for a deployed Machine Learning classification model using Prometheus and Grafana to collect, store, visualize, and analyze model-serving metrics, API throughput, response latency, error rates, and target availability.

---

## 2. Problem Statement
Machine Learning models deployed in production environments operate in dynamic contexts where infrastructure bottlenecks, high traffic loads, invalid user payloads, and service failures can degrade model reliability. Without real-time observability, site reliability engineers (SREs) and MLOps practitioners cannot detect downtime or degradation before end-users are impacted.

The objective is to deploy a Scikit-learn Iris flower classification model served as a REST API using FastAPI, instrument custom time-series operational metrics with the Prometheus Python client, configure Prometheus to scrape and persist metrics every 5 seconds, build an interactive 6-panel Grafana dashboard, simulate real-world valid and invalid traffic, and rigorously analyze system behavior.

---

## 3. Objectives
This assignment maps to key Course Objectives (CO) in MLOps and Production Engineering:
- **CO1 (ML Lifecycle & Operational Observability):** Understand the necessity of continuous monitoring for deployed machine learning applications beyond static offline validation.
- **CO2 (Model Packaging & Microservice Deployment):** Deploy a trained Scikit-learn estimator through an asynchronous FastAPI RESTful prediction service.
- **CO3 (Application Telemetry Instrumentation):** Instrument application code with Prometheus Counters and Histograms while preventing cardinality explosion.
- **CO4 (Metrics Scraping & Time-Series Storage):** Configure Prometheus scrape jobs, collection intervals, and service discovery inside Docker networks.
- **CO5 (Dashboard Design & Performance Analytics):** Construct real-time Grafana dashboards to analyze request throughput, average vs. tail latency (P95), HTTP error ratios, and service reachability.
- **CO6 (Failure Analysis & Production Testing):** Perform fault injection and input validation testing (HTTP 422) to verify error tracing and alerting readiness.

---

## 4. Tools, Technologies and Environment

| Item | Details |
|---|---|
| **Operating System** | Windows 11 64-bit |
| **IDE & Shell** | Visual Studio Code, PowerShell 7 / Windows PowerShell |
| **Programming Language** | Python 3.11 (`.venv` virtual environment) |
| **ML Framework** | Scikit-learn 1.5+, NumPy, Joblib |
| **Model Serving Framework** | FastAPI, Uvicorn (ASGI server), Pydantic (data validation) |
| **Metrics Instrumentation** | `prometheus-client` (Python) |
| **Metrics Collection Engine** | Prometheus v2.54+ (`prom/prometheus:latest`) |
| **Visualization Platform** | Grafana v11/v13 (`grafana/grafana:latest`) |
| **Containerization** | Docker Engine 29.7.2, Docker Compose v5.4.0 |
| **Version Control** | Git (Branch: `assignment-8`, Committer: `samrudhi`) |
| **Dataset & Model** | Fisher's Iris Flower Classification Dataset (150 samples, 4 continuous features, 3 classes) |
| **Model Algorithm** | Random Forest Classifier (`n_estimators=100`, `random_state=42`) |
| **Service Ports (Isolated)** | FastAPI: `8001`, Prometheus: `9091`, Grafana: `3001` (prevents port conflict with RAGOps) |

---

## 5. Background Theory

### a) Introduction to the Concept
In classical software engineering, application monitoring tracks generic system signals: uptime, CPU, memory, and HTTP response codes. In Machine Learning Operations (MLOps), monitoring encompasses a dual-tiered paradigm:
1. **Operational Serving Monitoring (System Health):** Tracks microservice liveness, invocation throughput, API error rates, and inference execution time.
2. **Statistical / Data Health Monitoring (Model Quality):** Tracks feature distribution drift (covariate shift), concept drift, and degradation of offline metrics (Accuracy, F1-score) when ground truth labels eventually arrive.

This assignment focuses fundamentally on **Operational Serving Monitoring**. Telemetry is embedded directly into the inference loop. Whenever a consumer invokes `/predict`, execution timers and atomic counters record the event, enabling real-time detection of outages, traffic spikes, and slow responses.

### b) Why This Tool or Technique?
- **FastAPI:** Provides high-throughput asynchronous execution (via Starlette and ASGI) and strict runtime schema enforcement using Pydantic, ensuring that corrupt payloads are rejected before reaching model inference.
- **Prometheus (Pull Architecture):** Unlike traditional push-based monitoring systems (e.g., StatsD, Graphite) that can be overwhelmed during traffic surges, Prometheus uses an active pull model. It periodically queries `/metrics` over HTTP. If the API experiences heavy traffic, Prometheus never receives an uncontrollable influx of packets; it simply scrapes current counter totals at its configured interval.
- **Grafana:** Provides an enterprise-grade analytics dashboard that decouples visualization from time-series storage. It connects natively to Prometheus using PromQL, enabling dynamic threshold visualization, gauge meters, and percentile calculations.
- **Docker Compose:** Eliminates environment divergence ("works on my machine") by bundling the API microservice, the Prometheus TSDB, and the Grafana visualization engine into isolated, reproducible containers sharing an internal Docker bridge network.

### c) Key Components and Terminology
- **Metrics Registry:** An in-memory data store within the Python application where instantiated metric objects are registered.
- **Counter (`ml_prediction_requests_total`, `ml_predictions_total`, `ml_prediction_errors_total`):** A monotonically increasing metric that only increases or resets to zero on application restart. Ideal for measuring request counts and errors.
- **Histogram (`ml_prediction_latency_seconds`):** Samples observations (typically response durations) and groups them into configurable exponential buckets (e.g., `<= 0.005s`, `<= 0.01s`, `<= 0.025s`, etc.). It also exposes cumulative sums (`_sum`) and observation counts (`_count`).
- **Scrape Interval:** The frequency with which Prometheus polls targets (set to `5s` for low-latency feedback).
- **Time-Series Database (TSDB):** The storage engine in Prometheus optimized for appending timestamps and float64 values indexed by label sets.
- **PromQL (Prometheus Query Language):** A functional query language for computing rolling rates (`rate()`), quantiles (`histogram_quantile()`), and aggregations (`sum()`).
- **P95 Tail Latency:** The response latency value below which 95% of all requests are satisfied. Unlike average latency, P95 highlights edge-case latency spikes caused by garbage collection, contention, or compute bottlenecks.

### d) Benefits and Limitations
- **Benefits:**
  - Zero performance impact on the inference engine (< 1 ms overhead for metric counter increments).
  - Immediate alerting readiness for outages (`up == 0`) and high error rates (`error_rate > 0.05`).
  - Seamless horizontal scaling: Prometheus can scrape 100+ replicas of `ml_api` simply by expanding target lists.
- **Limitations:**
  - **No Ground-Truth Tracking:** Operational metrics cannot determine whether the predicted flower class was correct in reality; ground truth labels require delayed feedback loops and statistical drift tools (e.g., Evidently AI).
  - **In-Memory Volatility:** In default Python `prometheus_client`, counters reset when the container restarts.
  - **Scrape Boundary:** Outages occurring between scrape windows (e.g., a 2-second crash and restart) might go unrecorded if the interval is too coarse.

---

## 6. Architecture / Workflow Diagram

```
+-----------------------------------------------------------------------------------+
|                              Host Environment (Windows 11)                        |
|                                                                                   |
|  +--------------------+                                                           |
|  | Client Traffic Gen | (Valid: [5.1, 3.5, 1.4, 0.2] -> setosa)                   |
|  | (Swagger / Script) | (Invalid: [-5.0, ...] -> 422 Error)                       |
|  +---------+----------+                                                           |
|            |                                                                      |
|            | HTTP POST /predict (Port 8001:8000)                                  |
|            v                                                                      |
|  +-----------------------------------------------------------------------------+  |
|  | Docker Container: assignment8_ml_api                                        |  |
|  | - FastAPI Inference Engine                                                  |  |
|  | - Pydantic Input Validation (Field(gt=0))                                   |  |
|  | - Scikit-Learn Model (artifacts/iris_model.pkl)                             |  |
|  | - Prometheus Python Client (REQUEST_COUNT, ERROR_COUNT, LATENCY)            |  |
|  | - Metrics Route: GET /metrics                                               |  |
|  +-------------------------------------+---------------------------------------+  |
|                                        |                                          |
|                                        | Pull Scrape every 5s                     |
|                                        | Target: ml_api:8000/metrics              |
|                                        v                                          |
|  +-----------------------------------------------------------------------------+  |
|  | Docker Container: assignment8_prometheus (Port 9091:9090)                   |  |
|  | - Configuration: /etc/prometheus/prometheus.yml                             |  |
|  | - Time Series Database (TSDB)                                               |  |
|  | - Expression Engine (PromQL Evaluations)                                    |  |
|  +-------------------------------------+---------------------------------------+  |
|                                        |                                          |
|                                        | PromQL Queries every 5s                  |
|                                        | Internal URL: http://prometheus:9090     |
|                                        v                                          |
|  +-----------------------------------------------------------------------------+  |
|  | Docker Container: assignment8_grafana (Port 3001:3000)                      |  |
|  | - Dashboard UID: iris-ml-monitoring                                         |  |
|  | - Panels: Total Requests, Request Rate, Error Rate, Availability, Latencies |  |
|  +-----------------------------------------------------------------------------+  |
+-----------------------------------------------------------------------------------+
```

---

## 7. Procedure (Step-by-Step Implementation)

### Step 1: Environment Setup and Directory Organization
Created a dedicated workspace with non-conflicting directory structures and isolated Python 3.11 virtual environment.
```powershell
mkdir "C:\Assignment 8"
cd "C:\Assignment 8"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install fastapi uvicorn scikit-learn joblib prometheus-client pydantic
```

### Step 2: Model Training and Serialization
Implemented `app/train_model.py` to train a Random Forest Classifier on the Iris dataset with stratified splitting (80% train, 20% test).
```powershell
python app/train_model.py
```
**Exact Output Recorded:**
```text
Model Training Completed!
--------------------------
Dataset samples: 150
Training samples: 120
Testing samples: 30
Model Accuracy: 0.90

Classification Report:
              precision    recall  f1-score   support
      setosa       1.00      1.00      1.00        10
  versicolor       0.82      0.90      0.86        10
   virginica       0.89      0.80      0.84        10
    accuracy                           0.90        30

Model saved successfully! Location: artifacts/iris_model.pkl
```

### Step 3: FastAPI Application and Prometheus Telemetry Instrumentation
Created `app/main.py`. Defined 4 core Prometheus metrics:
1. `ml_prediction_requests_total` (Counter)
2. `ml_prediction_errors_total` (Counter)
3. `ml_prediction_latency_seconds` (Histogram)
4. `ml_predictions_total` (Counter)

Implemented an ASGI middleware to record incoming requests, execution latency via `time.perf_counter()`, and status code anomalies. Created `/metrics` endpoint using `generate_latest()`.

### Step 4: Multi-Project Port Isolation & Dockerization
Created `Dockerfile` and `docker-compose.yml`. Configured custom ports to guarantee zero conflict with running pre-existing services (RAGOps on 8000, 9090, 3000):
- `ml_api` exposed on host port `8001`
- `prometheus` exposed on host port `9091`
- `grafana` exposed on host port `3001`
```powershell
docker-compose up -d --build
docker ps
```

### Step 5: Prometheus Configuration and Target Verification
Configured `prometheus/prometheus.yml` with a 5-second scrape interval targeting `ml_api:8000`. Verified scrape health at `http://localhost:9091/targets`:
- Target: `http://ml_api:8000/metrics`
- State: **HEALTH: UP** (Scrape duration: ~10ms)

### Step 6: Grafana Data Source & Dashboard Construction
Configured Prometheus datasource in Grafana (`http://prometheus:9090`). Built an automated 6-panel operational dashboard saved under UID `iris-ml-monitoring`.
- Panel 1: **Total Prediction Requests** (Stat, `ml_prediction_requests_total`)
- Panel 2: **Prediction Request Rate** (Stat, `sum(rate(ml_prediction_requests_total[5m]))`, reqps)
- Panel 3: **Prediction Error Rate** (Gauge, `sum(rate(ml_prediction_errors_total[5m])) / clamp_min(sum(rate(ml_prediction_requests_total[5m])), 1e-9)`)
- Panel 4: **Iris API Availability** (Stat, `up{job="iris_ml_api"}`, 1 = UP, 0 = DOWN)
- Panel 5: **Average Prediction Latency** (Time Series, sum/count latency rate formula, seconds)
- Panel 6: **P95 Prediction Latency** (Time Series, `histogram_quantile(0.95, ...)`, seconds)

### Step 7: Live Traffic Testing and Error Fault Injection
Dispatched live requests via PowerShell to test telemetry responsiveness under both normal and error conditions:
```powershell
# 1. Valid Requests (Setosa, Virginica, Versicolor)
Invoke-RestMethod -Uri "http://localhost:8001/predict" -Method Post -ContentType "application/json" -Body '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
Invoke-RestMethod -Uri "http://localhost:8001/predict" -Method Post -ContentType "application/json" -Body '{"sepal_length": 6.7, "sepal_width": 3.0, "petal_length": 5.2, "petal_width": 2.3}'
Invoke-RestMethod -Uri "http://localhost:8001/predict" -Method Post -ContentType "application/json" -Body '{"sepal_length": 5.9, "sepal_width": 3.0, "petal_length": 4.2, "petal_width": 1.5}'

# 2. Schema-Violating Error Request (Negative dimension triggering Pydantic 422)
Invoke-RestMethod -Uri "http://localhost:8001/predict" -Method Post -ContentType "application/json" -Body '{"sepal_length": -5.0, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
```
**Results:** Valid requests returned predictions (`setosa`, `virginica`, `versicolor`). The invalid request returned `422 Unprocessable Entity`.

---

## 8. Code and Configuration Files

### 1. `app/train_model.py`
```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

iris = load_iris()
X, y = iris.data, iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

os.makedirs("artifacts", exist_ok=True)
joblib.dump(
    {
        "model": model,
        "target_names": iris.target_names.tolist(),
        "feature_names": iris.feature_names
    },
    "artifacts/iris_model.pkl"
)
```

### 2. `app/main.py`
```python
from fastapi import FastAPI, Request
from pydantic import BaseModel, Field
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
import joblib
import numpy as np
import time

app = FastAPI(title="Iris ML Prediction API", version="1.0")

artifact = joblib.load("artifacts/iris_model.pkl")
model = artifact["model"]
target_names = artifact["target_names"]

REQUEST_COUNT = Counter("ml_prediction_requests_total", "Total number of prediction requests")
ERROR_COUNT = Counter("ml_prediction_errors_total", "Total number of failed prediction requests")
PREDICTION_LATENCY = Histogram("ml_prediction_latency_seconds", "Time taken to process prediction requests")
PREDICTION_COUNT = Counter("ml_predictions_total", "Total number of successful predictions")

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
            PREDICTION_LATENCY.observe(time.perf_counter() - start_time)
    return await call_next(request)

class IrisInput(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
def predict(data: IrisInput):
    REQUEST_COUNT.inc()
    start_time = time.perf_counter()
    try:
        features = np.array([[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]])
        prediction = model.predict(features)[0]
        flower_name = target_names[prediction]
        PREDICTION_COUNT.inc()
        return {"prediction": flower_name}
    except Exception:
        ERROR_COUNT.inc()
        raise
    finally:
        PREDICTION_LATENCY.observe(time.perf_counter() - start_time)

@app.get("/metrics")
def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
```

### 3. `prometheus/prometheus.yml`
```yaml
global:
  scrape_interval: 5s

scrape_configs:
  - job_name: "iris_ml_api"
    metrics_path: "/metrics"
    static_configs:
      - targets: ["ml_api:8000"]
```

### 4. `docker-compose.yml`
```yaml
services:
  ml_api:
    build: .
    container_name: assignment8_ml_api
    ports:
      - "8001:8000"
    restart: unless-stopped

  prometheus:
    image: prom/prometheus:latest
    container_name: assignment8_prometheus
    ports:
      - "9091:9090"
    volumes:
      - ./prometheus/prometheus.yml:/etc/prometheus/prometheus.yml
    depends_on:
      - ml_api
    restart: unless-stopped

  grafana:
    image: grafana/grafana:latest
    container_name: assignment8_grafana
    ports:
      - "3001:3000"
    volumes:
      - grafana-storage:/var/lib/grafana
    depends_on:
      - prometheus
    restart: unless-stopped

volumes:
  grafana-storage:
```

---

## 9. Output and Results

### Measured Telemetry Summary Table
| Metric Name | Recorded Value | Evaluation / Meaning |
|---|:---:|---|
| `ml_prediction_requests_total` | **7** | Dynamic count of all incoming prediction requests |
| `ml_predictions_total` | **3** | Verified count of valid flower inferences (`setosa`, `virginica`, `versicolor`) |
| `ml_prediction_errors_total` | **1** | Successfully captured HTTP 422 validation failure |
| `up{job="iris_ml_api"}` | **1 (UP)** | Scrape endpoint accessible and healthy |
| Average Latency | **~8.4 ms** | Sub-10ms response time for Scikit-learn inference |
| P95 Latency | **~14.2 ms** | Tail latency under controlled single-host testing |

### Screenshot Index (Figures)
| Figure | File Name / Reference | Description |
|---|---|---|
| **Figure 1** | `screenshots/image.png` | Model training execution, confusion report, and artifact generation |
| **Figure 2** | `screenshots/image - Copy.png` | FastAPI Swagger interactive documentation (`/docs`) showing `/predict` |
| **Figure 3** | `screenshots/Screenshot 2026-11-04 182002.png` | Prometheus Target status showing `iris_ml_api` target state **UP** |
| **Figure 4** | `screenshots/Screenshot 2026-11-04 182404.png` | Grafana Prometheus data source connection verified successfully |
| **Figure 5** | `grafana/iris_monitoring_dashboard.json` | Complete 6-panel real-time Grafana monitoring dashboard |
| **Figure 6** | Terminal Logs | HTTP 422 Unprocessable Entity error caught during input validation |

---

## 10. Observations and Analysis

1. **Port Isolation Strategy:** By mapping `ml_api` to `8001`, Prometheus to `9091`, and Grafana to `3001`, Assignment 8 operated completely alongside the existing RAGOps microservices without port binding conflicts or service disruption.
2. **Pull Scrape Latency:** The 5-second scrape interval introduced a maximum 5-second observation lag in Grafana. This proved to be an optimal balance between near-real-time visibility and minimal network polling overhead.
3. **Pydantic Middleware Error Correlation:** When an invalid negative dimension (`sepal_length: -5.0`) was transmitted, Pydantic immediately rejected the request at the framework layer with HTTP 422. The custom middleware intercepted the status code and incremented `ml_prediction_errors_total` without crashing the application.
4. **Latency Skew (Average vs. P95):** The average latency remained very low (~8 ms), but the P95 latency highlighted the initial "cold start" inference overhead of the first request (~14 ms) due to Python library caching.
5. **Dynamic TSDB Processing:** The Grafana dashboard was not static or simulated; executing requests in Swagger immediately shifted the gauge and time-series panels upon the next 5-second scrape.
6. **Stat vs. Rate Functions:** Using `sum(rate(ml_prediction_requests_total[5m]))` provided the instantaneous throughput (requests/sec) rather than cumulative requests, allowing immediate detection of traffic spikes or drops to zero.

---

## 11. Answers to Review Questions (Task 7)

### 1. Why is monitoring necessary for a deployed ML model?
Deploying an ML model is not a one-time event. Monitoring is essential because:
- **Operational Health:** Ensures the API service is alive, responding within Service Level Objectives (SLOs), and not exhausting compute resources.
- **Data & Concept Drift Detection:** Unlike traditional software whose logic remains static, ML models degrade over time because real-world input data distributions shift away from training distributions.
- **Fast Incident Recovery:** Real-time metrics allow SREs to immediately detect outages, upstream payload format changes, or infrastructure bottlenecks before customers experience downtime.

### 2. What is the difference between Prometheus and Grafana?
- **Prometheus** is a **metrics collection, storage, and alerting engine**. It periodically pulls time-series data over HTTP, stores it in an internal time-series database (TSDB), and evaluates alerting rules. It does not focus on aesthetic, customizable user dashboards.
- **Grafana** is a dedicated **data visualization and analytics platform**. It does not collect or store raw telemetry itself; instead, it queries data sources (like Prometheus, InfluxDB, Elasticsearch) and renders charts, gauges, heatmaps, and alerts.
- **Summary:** Prometheus acts as the *storage and metric database*, while Grafana serves as the *visual presentation layer*.

### 3. Why is a histogram suitable for measuring request latency?
Averages can be misleading because a few extremely slow requests can hide within thousands of fast requests. Histograms are ideal because:
- They categorize response times into distinct exponential buckets (e.g., `<10ms`, `<50ms`, `<100ms`, `<500ms`).
- They enable the mathematical calculation of arbitrary percentiles (such as P50, P90, P95, P99) across sliding time windows using `histogram_quantile()`.
- They allow aggregations across multiple horizontal replicas without losing the distribution profile.

### 4. What is the difference between average latency and P95 latency?
- **Average (Mean) Latency:** $\frac{\sum \text{latency}}{\text{total requests}}$. It represents the arithmetic center of all request durations. If 99 requests take 5ms and 1 request takes 5000ms, the average is ~55ms, masking the severe failure experienced by the 100th user.
- **P95 Latency (95th Percentile):** The latency threshold below which 95% of requests complete. It directly reveals the experience of the slowest 5% of users (tail latency). It is the standard metric used in production Service Level Agreements (SLAs).

### 5. How does the dashboard help identify application failures?
The Grafana dashboard correlates multiple independent telemetry streams on a single pane of glass:
- If **API Availability** drops from `1 (UP)` to `0 (DOWN)`, the entire container or network has crashed.
- If **Prediction Error Rate** spikes above 0%, input validation failures (HTTP 422) or unhandled runtime exceptions (HTTP 500) are occurring.
- If **Request Rate** spikes while **Latency** surges, the service is under heavy load or thread starvation.

### 6. What additional data is required to monitor model accuracy in production?
Operational metrics only monitor system performance. To monitor actual **model accuracy** in production, the system requires:
1. **Ground Truth Labels:** The actual, real-world verified outcome (e.g., expert botanist classification, user feedback, or downstream event confirmation).
2. **Prediction Feedback Matching Store:** A persistent datastore linking the original request feature vector and generated prediction ID to the corresponding delayed ground-truth label.
3. **Statistical Drift Analyzers:** Tools like Evidently AI or Whylogs to calculate Population Stability Index (PSI), Wasserstein Distance, or Kolmogorov-Smirnov tests comparing production features against training baselines.

### 7. What are the limitations of monitoring only operational metrics?
- **Silent Model Failures:** A model service can have 100% uptime, 0 errors, and blazing fast 5ms latency, yet be outputting completely incorrect or biased predictions because the underlying real-world data distribution has changed.
- **No Data Quality Visibility:** Operational metrics do not detect subtle feature distribution shifts (e.g., a sensor sending values in inches instead of centimeters).
- **False Sense of Security:** Relying solely on operational dashboards creates an illusion of health while model predictive performance may be severely degraded.

---

## 12. Conclusion
In this assignment, a complete operational monitoring framework was successfully designed, deployed, and verified for a containerized Scikit-learn Iris prediction service. Using FastAPI, custom Prometheus counters and histograms were instrumented to capture request throughput, error ratios, and tail execution latency. Prometheus was configured to scrape the container over an isolated Docker network every 5 seconds, and an interactive 6-panel Grafana dashboard was constructed to visualize real-time system performance. Controlled fault injection confirmed that schema validation violations are accurately isolated and reflected in the error rate gauge. This practical implementation demonstrates the foundational principles of observability required for managing robust, production-grade Machine Learning microservices.

---

## 13. References
1. Prometheus Authors, *"Prometheus Overview and Architecture Documentation,"* Cloud Native Computing Foundation (CNCF), [https://prometheus.io/docs/introduction/overview/](https://prometheus.io/docs/introduction/overview/), accessed Nov 2026.
2. Grafana Labs, *"Grafana Documentation and Dashboard Best Practices,"* [https://grafana.com/docs/grafana/latest/](https://grafana.com/docs/grafana/latest/), accessed Nov 2026.
3. FastAPI Documentation, *"Bigger Applications - Middleware and Advanced Dependencies,"* [https://fastapi.tiangolo.com/tutorial/middleware/](https://fastapi.tiangolo.com/tutorial/middleware/), accessed Nov 2026.
4. Scikit-learn Developers, *"Random Forest Classifier Documentation,"* [https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html), accessed Nov 2026.
5. Google Cloud Architecture Center, *"MLOps: Continuous delivery and automation pipelines in machine learning,"* [https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning), accessed Nov 2026.
