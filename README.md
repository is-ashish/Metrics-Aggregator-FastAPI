# 📊 Metrics Aggregator

A lightweight **In-Memory Metrics Aggregator** built with **FastAPI**.  
It records execution times (latencies) for named service operations and provides real-time statistical summaries using a **sliding time window**.

---

## ✨ Features

- Record latency data points with automatic timestamps
- Calculate rolling averages filtered by a sliding window
- Get min / max / avg snapshots per metric
- Expired data automatically excluded from queries
- Pure in-memory storage — no database required

---

## 📂 Project Structure

```
metrics_aggregator/
├── main.py        # FastAPI app — endpoints and logic
└── README.md      # Documentation
```

---

## ⚙️ Requirements

- Python 3.9+
- FastAPI
- Uvicorn

---

## 📦 Installation

```bash
pip install fastapi uvicorn
```

---

## 🚀 Running the Server

```bash
uvicorn main:app --reload
```

- Server: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## 🔧 Configuration

```python
WINDOW_SIZE = 60  # seconds — data older than this is excluded
```

---

## 🔗 API Endpoints

### `GET /`

Health check.

**Response:**
```json
{ "response": "welcome to metric-aggregator" }
```

---

### `POST /record`

Record a latency data point.

**Request Body:**
```json
{
  "name": "api",
  "durationMs": 120
}
```

**Response:**
```json
{
  "status": "OK",
  "timestamp": 1714041600,
  "duration": 120,
  "request_name": "api"
}
```

**curl Example:**
```bash
curl -X POST http://localhost:8000/record \
     -H 'Content-Type: application/json' \
     -d '{"name": "api", "durationMs": 120}'
```

---

### `GET /average/{name}`

Rolling average of all non-expired points.

**Response:**
```json
{
  "metric_name": "api",
  "average_time": 150.0,
  "count": 2
}
```

**curl Example:**
```bash
curl http://localhost:8000/average/api
```

---

### `GET /snapshot/{name}`

Min / max / avg for all non-expired points.

**Response:**
```json
{
  "metrics": "api",
  "avg": 150.0,
  "max": 200,
  "min": 100
}
```

**curl Example:**
```bash
curl http://localhost:8000/snapshot/api
```

---

## ⏱ Sliding Window Behaviour

```
WINDOW_SIZE = 60s

T=0s    record("api", 100)  →  avg = 100.0
T=30s   record("api", 200)  →  avg = 150.0  (both valid)
T=65s   getAverage("api")   →  avg = 200.0  (T=0s expired)
T=95s   getAverage("api")   →  avg = 0.0    (all expired)
```

---

## 🗂 In-Memory Storage Structure

```python
Metrics_Store = {
    "api": [(timestamp, durationMs), (timestamp, durationMs)],
    "db":  [(timestamp, durationMs)],
}
```

> All data is lost on server restart.

---

## 🔄 Example Workflow

```bash
# Record latencies
curl -X POST http://localhost:8000/record \
     -d '{"name": "api", "durationMs": 100}'

curl -X POST http://localhost:8000/record \
     -d '{"name": "api", "durationMs": 200}'

# Get average
curl http://localhost:8000/average/api
# → { "metric_name": "api", "average_time": 150.0, "count": 2 }

# Get snapshot
curl http://localhost:8000/snapshot/api
# → { "metrics": "api", "avg": 150.0, "max": 200, "min": 100 }
```

---

## 🚀 Future Improvements

- Thread safety with `threading.RLock()` for concurrent requests
- Background cleanup of expired data points
- `GET /snapshot` to return all metrics at once
- Persistent storage with Redis or a time-series DB
- Docker support
