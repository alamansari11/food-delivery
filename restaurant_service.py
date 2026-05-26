import json
import time

from fastapi import FastAPI, Header, HTTPException, Request

from utils import verify_signature

app = FastAPI()


@app.post("/webhooks/new-order")
async def receive_order(
    request: Request,
    x_signature: str = Header(None),
):
    raw_body = await request.body()

    # Verify webhook signature
    if not verify_signature(raw_body, x_signature):
        raise HTTPException(
            status_code=401,
            detail="Invalid signature",
        )

    payload = json.loads(raw_body)

    order_id = payload["order_id"]
    customer = payload["customer"]
    items = payload["items"]
    total = payload["total"]

    print("\n=== NEW ORDER RECEIVED ===")
    print(f"Order ID: {order_id}")
    print(f"Customer: {customer}")
    print(f"Items: {items}")
    print(f"Total: ₹{total}")

    # Simulate kitchen processing
    print("Kitchen preparing order...")
    time.sleep(2)

    print("Order accepted!")

    return {
        "status": "accepted",
        "estimated_time": "20 mins",
    }