import requests

def fetch_transactions():
    # Placeholder: Replace with actual integration logic
    # Example: fetch data from business website's API
    # response = requests.get("https://business.com/api/transactions")
    # return response.json()
    return [
        {"id": 1, "date": "2025-08-20", "desc": "Sale", "amount": 5000, "type": "income"},
        {"id": 2, "date": "2025-08-20", "desc": "Purchase", "amount": -1200, "type": "expense"},
        # ...
    ]
