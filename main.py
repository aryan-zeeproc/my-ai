from fastapi import FastAPI, Request
import base64
import json

app = FastAPI()

@app.post("/")
def root():
    return {"message": "Hello from App B!"}

@app.post("/receive")
async def receive_message(request: Request):
    try:
        body = await request.json()
    except json.JSONDecodeError:
        print("❌ Failed to decode JSON")
        return {"error": "Invalid JSON payload"}

    message_data = body.get("message", {}).get("data")

    if message_data:
        try:
            decoded = base64.b64decode(message_data).decode("utf-8")
            print("📩 Received message:", decoded)
            
        except Exception as e:
            print("❌ Failed to decode base64:", e)
            return {"error": "Invalid base64 data"}
    else:
        print("⚠️ No data in message")

    return {"status": "received"}

import time
@app.post("/do-work")
async def do_work(request: Request):
    body = await request.json()
    msg = body.get("message")

    print(f"👷 Doing heavy work for: {msg}")
    time.sleep(120)  # Simulate 2-minute task
    print("✅ Work done.")

    return {"status": "done"}
