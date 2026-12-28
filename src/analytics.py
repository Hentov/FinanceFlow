import pandas as pd

def load_transactions(path):
    df = pd.read_csv(path)
    required = ["date","description","category","type","amount"]
    for column in required:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

        
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    df = df.dropna(subset=["amount", "date"])
    df["category"] = df["category"].fillna("unknown")

    df["type"] = df["type"].str.strip().str.lower()
    df = df[df["type"].isin(["income", "expense"])]

    return df


def total_income(df):
    income = df[df["type"] == "income"]
    return income["amount"].sum()

def total_expenses(df):
    expenses = df[df["type"] == "expense"]
    return expenses["amount"].sum()

def net_cash_flow(df):
    return total_income(df) - total_expenses(df)


df = load_transactions("data/sample_transactions.csv")
print("Total Income:" , total_income(df))
print("Total Expenses:" , total_expenses(df))
print("Net cash flow:" , net_cash_flow(df))
print("Total transactions: ", len(df))