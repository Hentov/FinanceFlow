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




df = load_transactions("data/messy_transactions.csv")
print(df)
