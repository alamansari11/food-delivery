
to run:
uvicorn restaurant_service:app --port 8001 --reload


python order_service.py

How This Works
Frontend
   ↓
Order Service (webhook send)
   ↓
Kafka / RabbitMQ
   ↓
Webhook Dispatcher
   ↓
Restaurant Systems (webhook recieve)


basically restaurant system will have api endpoint which will be consumed by order service when new order arrives 
