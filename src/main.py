from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI(title="Metrics Aggregator")

WINDOW_SIZE = 60

# In-memory store: { metric_name: [(timestamp, durationMs), ...] }
Metrics_Store = {}
    
# Request body model
class RecordRequest(BaseModel):
    name: str
    durationMs: int
    
@app.get("/")
def homepage():
    return {"response": "welcome to metric-aggregator"}
    
@app.post("/record")
def record_metric(request: RecordRequest):
    currentTime = int(time.time())
    # Initialize list if metric not present
    if request.name not in Metrics_Store:
        Metrics_Store[request.name] = []
    #append new data point
    Metrics_Store[request.name].append((currentTime,request.durationMs))
    return {
        "status": "OK",
        "timestamp": currentTime,
        "duration": request.durationMs,
        "request_name": request.name,
    }
    
    
@app.get("/average/{name}")
def get_average(name: str):
    currentTime = int(time.time())
    if name not in Metrics_Store:
        return {"metric": name, "average": 0.0, "count": 0}
    valid_data = []     #filter valid points
    for (ts, duration) in Metrics_Store[name]:
        age = currentTime-ts # how old that point is been
        print("age", age)
        if age<=WINDOW_SIZE: # check within windows size
            valid_data.append(duration)

    if not valid_data:
        return {"metric":name, "average":0.0, "count":0}
    avg = sum(valid_data)/len(valid_data)
    
    return {
        "metric_name": name,
        "average_time": avg,
        "count": len(valid_data)
    }
    
@app.get("/snapshot/{name}")
def snapshot(name: str):
    currentTime = int(time.time())
    if name not in Metrics_Store:
        return {"metric":name,"max":0,"min":0}
    # filter valid data
    valid_data = []
    for (ts, duration) in Metrics_Store[name]:
        age = currentTime-ts
        if age<=WINDOW_SIZE:
            valid_data.append(duration)
    if not valid_data:
        return {"metric":name,"max":0,"min":0}
    

    return {
        "metrics": name,
        "avg": sum(valid_data)/len(valid_data),
        "max": max(valid_data),
        "min": min(valid_data)
    }
    