import pandas as pd

def preprocess_data(path):
    df = pd.read_csv(path)

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    # Aggregate daily demand
    df_daily = df.groupby("date")["sales"].sum().reset_index()

    return df_daily


if __name__ == "__main__":
    df = preprocess_data("data/raw/sales_data.csv")
    df.to_csv("data/processed/processed_sales.csv", index=False)
