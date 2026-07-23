import statistics
import time

import requests

BASE_URL = "https://fraud-api-1052711872085.asia-south1.run.app" 

sample_transaction = {
    "TransactionAmt": 125.50,
    "ProductCD": "W",
    "card1": 13926
}


def test_health():
    response = requests.get(f"{BASE_URL}/health")

    assert response.status_code == 200

    print("Health OK")


def test_prediction():

    response = requests.post(
        f"{BASE_URL}/predict?explain=false",
        json=sample_transaction,
    )

    print("Status Code:", response.status_code)

    assert response.status_code == 200

    data = response.json()

    assert "fraud_probability" in data
    assert "is_fraud_prediction" in data
    assert "threshold_used" in data
    assert "confidence_level" in data
    assert "model_version" in data
    assert "prediction_time_ms" in data
    assert "top_features" in data

    print("\nPrediction Test Passed")
    print(f"Fraud Probability : {data['fraud_probability']:.4f}")
    print(f"Prediction        : {data['is_fraud_prediction']}")
    print(f"Confidence        : {data['confidence_level']}")


def benchmark():

    latencies = []

    for _ in range(20):

        start = time.perf_counter()

        requests.post(
            f"{BASE_URL}/predict",
            json=sample_transaction,
        )

        latencies.append(
            (time.perf_counter() - start) * 1000
        )

    print(f"Mean: {statistics.mean(latencies):.2f} ms")

    latencies.sort()

    p95 = latencies[int(len(latencies) * 0.95) - 1]

    print(f"P95: {p95:.2f} ms")


if __name__ == "__main__":

    test_health()

    test_prediction()

    benchmark()