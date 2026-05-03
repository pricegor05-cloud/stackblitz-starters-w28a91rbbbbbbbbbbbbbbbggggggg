from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import yfinance as yf
import random

app = FastAPI()

# allow StackBlitz frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

WATCHLIST = ["AAPL", "TSLA", "NVDA", "SPY"]

paper_account = {
    "balance": 10000,
    "trades": []
}

def ai_signal(price):
    score = random.randint(-2, 2)
    if score >= 1:
        return "CALL"
    elif score <= -1:
        return "PUT"
    return "HOLD"


@app.get("/scan")
def scan():
    results = {}

    for ticker in WATCHLIST:
        data = yf.download(ticker, period="1d", interval="5m")

        if data.empty:
            continue

        price = float(data["Close"].iloc[-1])
        signal = ai_signal(price)

        # paper trade simulation
        if signal != "HOLD":
            paper_account["trades"].append({
                "ticker": ticker,
                "signal": signal,
                "price": price
            })

        results[ticker] = {
            "price": price,
            "signal": signal
        }

    return {
        "market": results,
        "account": paper_account
    }