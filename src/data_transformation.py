import pandas as pd

def transform_transaction_data(df):
    records = []

    for _, row in df.iterrows():
        try:
            for item in row["data"]["data"]["transactionData"]:
                records.append({
                    "state": row["state"],
                    "year": row["year"],
                    "quarter": row["quarter"],
                    "type": item["name"],
                    "count": item["paymentInstruments"][0]["count"],
                    "amount": item["paymentInstruments"][0]["amount"]
                })
        except:
            continue

    return pd.DataFrame(records)