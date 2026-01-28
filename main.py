from fastapi import FastAPI, Request
import requests

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    print(data)
    return {"received": data}

@app.get("/trigger")
def trigger(event: str = "test", amount: int = 0):
    requests.post(
        "https://three-candle-stretegy.onrender.com/webhook",
        json={"event": event, "amount": amount}
    )
    return {"sent": True}
