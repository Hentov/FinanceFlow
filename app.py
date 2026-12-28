from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.analytics import total_income, total_expenses,net_cash_flow, load_transactions
from src.analytics import spending_by_category, largest_expenses,unusual_expenses, monthly_summary

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return{"status": "ok"}

@app.get("/summary")
def summary():
    df = load_transactions("data/sample_transactions.csv")
    return {
        "income": total_income(df),
        "expenses": total_expenses(df),
        "net_cash_flow": net_cash_flow(df),
        "transactions": len(df)
    }

@app.get("/categories")
def categories():
    df = load_transactions("data/sample_transactions.csv")
    return spending_by_category(df).reset_index().to_dict(orient="records")

@app.get("/largest")
def largest():
    df = load_transactions("data/sample_transactions.csv")
    return largest_expenses(df).to_dict(orient="records")

@app.get("/unusual")
def unusual():
    df = load_transactions("data/sample_transactions.csv")
    return unusual_expenses(df).to_dict(orient="records")


@app.get("/monthly")
def monthly():
    df = load_transactions("data/sample_transactions.csv")
    result = monthly_summary(df).reset_index()
    result["date"] = result["date"].astype(str)
    return result.to_dict(orient="records")


@app.get("/transactions")
def transactions():
    df = load_transactions("data/sample_transactions.csv")
    df["date"] = df["date"].astype(str)
    return df.to_dict(orient="records")


