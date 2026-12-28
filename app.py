from fastapi import FastAPI
from src.analytics import total_income, total_expenses,net_cash_flow, load_transactions

app = FastAPI()

@app.get("/health")
def health():
    return{"status": "ok"}

@app.get("/summary")
def summary():
    df = load_transactions("data/sample_transactions.csv")
    return {
        "income": total_income(df),
        "expenses": total_expenses(df),
        "net cash flow": net_cash_flow(df),
        "transactions": len(df)
    }