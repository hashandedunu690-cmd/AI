from fastapi import FastAPI
from app.services.fetcher import fetch_transactions
from app.services.ledger import generate_ledger
from app.services.reports import generate_reports

app = FastAPI()

@app.get("/fetch-transactions")
def fetch():
    return fetch_transactions()

@app.get("/generate-ledger")
def ledger():
    transactions = fetch_transactions()
    return generate_ledger(transactions)

@app.get("/reports")
def reports():
    transactions = fetch_transactions()
    ledger = generate_ledger(transactions)
    return generate_reports(ledger)
