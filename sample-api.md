```
(1)
#Create Metrics

curl -X POST "http://127.0.0.1:8000/record" \
     -H "Content-Type: application/json" \
     -d '{"name": "api", "durationMs": 120}'


### {"status":"OK","timestamp":1777101633793,"duration":120,"request_name":"api"}                                              


(2)
# POST Record two points
curl -X POST "http://127.0.0.1:8000/record" -H "Content-Type: application/json" -d '{"name": "api", "durationMs": 100}'
curl -X POST "http://127.0.0.1:8000/record" -H "Content-Type: application/json" -d '{"name": "api", "durationMs": 200}'

#Get average
curl "http://127.0.0.1:8000/average/api"



(3) 
# Record points
curl -X POST "http://127.0.0.1:8000/record" -H "Content-Type: application/json" -d '{"name": "api", "durationMs": 100}'
curl -X POST "http://127.0.0.1:8000/record" -H "Content-Type: application/json" -d '{"name": "api", "durationMs": 300}'
curl -X POST "http://127.0.0.1:8000/record" -H "Content-Type: application/json" -d '{"name": "api", "durationMs": 150}'

# Get snapshot
curl "http://127.0.0.1:8000/snapshot"

```