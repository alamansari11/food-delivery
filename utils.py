import hashlib
import hmac
import json

SECRET = "food-secret-key"


def generate_signature(payload: dict):
    body = json.dumps(payload).encode()

    signature = hmac.new(
        SECRET.encode(),
        body,
        hashlib.sha256,
    ).hexdigest()

    return signature, body


def verify_signature(body: bytes, signature: str):
    expected = hmac.new(
        SECRET.encode(),
        body,
        hashlib.sha256,
    ).hexdigest()

    return hmac.compare_digest(expected, signature)