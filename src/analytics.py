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

def spending_by_category(df):
    expenses = df[df["type"] == "expense"]
    return expenses.groupby("category")["amount"].sum().sort_values(ascending=False)

def monthly_summary(df):
    month = df["date"].dt.to_period("M")
    total = df.groupby([month,"type"])["amount"].sum()
    return total.unstack(fill_value = 0)

def largest_expenses(df, n=5):
    expenses = df[df["type"] == "expense"]
    return expenses.nlargest(n,"amount")

def unusual_expenses(df, multiplier = 5):
    expenses = df[df["type"] == "expense"]
    typical = expenses.groupby("category")["amount"].transform("median")
    return expenses[expenses["amount"] > typical * multiplier]

def category_percentages(df):
    return (spending_by_category(df)/total_expenses(df)*100).round(1)
    

if __name__ == "__main__":

    df = load_transactions("data/sample_transactions.csv")
    print(category_percentages(df))