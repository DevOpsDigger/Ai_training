import requests

payload = {
    "service_name": "checkout-service",
    "alert_type": "HIGH_ERROR_RATE",
    "severity": "CRITICAL",
    "metric_name": "http_5xx_error_rate",
    "metric_value": 18.5,
    "description": "HTTP 5xx error rate increased after latest deployment"
}

response = requests.post("http://127.0.0.1:8000/alerts", json=payload)
print(response.json())