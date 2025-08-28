# fastapi-app-b/main.py
from fastapi import FastAPI, Request

app = FastAPI()


@app.post()
def root():
    return {"message": "Hello from AI Server!"}

@app.post("/receive")
async def receive_message(request: Request):
    data = await request.json()
    print("Received message:", data)
    return {"status": "received"}
