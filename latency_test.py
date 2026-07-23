import requests
import time

URL = "https://fraud-api-1052711872085.asia-south1.run.app/predict"

payload = {
    "TransactionID": 1,
    "TransactionAmt": 100.0,
    "ProductCD": "W"
}

latencies = [] 

for i in range(10):
    start = time.time()
    response = requests.post(URL, json=payload)
    elapsed = (time.time() - start) * 1000
    latencies.append(elapsed)
    print(f"Request {i+1}: {elapsed:.2f} ms - Status {response.status_code}")

print(f"\nMean Latency: {sum(latencies)/len(latencies):.2f} ms")