import requests

from utils import generate_signature

order_payload = {
    "order_id": "ORD-1001",
    "customer": "Alam",
    "items": [
        "Burger",
        "Fries",
        "Coke",
    ],
    "total": 499,
}

signature, body = generate_signature(order_payload)

headers = {
    "Content-Type": "application/json",
    "X-Signature": signature,
}

response = requests.post(
    "http://127.0.0.1:8001/webhooks/new-order",
    data=body,
    headers=headers,
)

print("\n=== RESTAURANT RESPONSE ===")
print(response.status_code)
print(response.json())