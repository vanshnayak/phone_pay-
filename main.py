from src.data_extraction import read_json_files
from src.database_connection import save_to_db
import pandas as pd
import os


# ================= TRANSFORMATION (MAP DATA) =================
def transform_map_data(df):
    records = []

    for _, row in df.iterrows():
        try:
            data = row["data"]

            if "data" in data and "hoverDataList" in data["data"]:
                for item in data["data"]["hoverDataList"]:
                    records.append({
                        "state": item["name"].lower(),
                        "year": int(row["year"]),
                        "quarter": int(row["quarter"]),
                        "count": item["metric"][0]["count"],
                        "amount": item["metric"][0]["amount"]
                    })
        except Exception:
            continue

    return pd.DataFrame(records)


# ================= MAIN FUNCTION =================
def main():
    print("🚀 Starting PhonePe Map Data Processing...")

    # Step 1: Read MAP JSON files (🔥 FIXED PATH)
    print("📂 Reading MAP JSON data...")
    df_raw = read_json_files("data/raw/map/transaction")

    if df_raw.empty:
        print("❌ No raw data found! Check path.")
        return
    else:
        print("✅ Raw data loaded!")
        print(df_raw.head())

    # Step 2: Transform
    print("🔄 Transforming map data...")
    df_clean = transform_map_data(df_raw)

    if df_clean.empty:
        print("❌ Transformation failed!")
        return
    else:
        print("✅ Data transformed!")
        print(df_clean.head())
        print(f"📊 Rows: {df_clean.shape[0]}")

    # Step 3: Save CSV
    print("💾 Saving CSV...")
    os.makedirs("data/processed", exist_ok=True)
    df_clean.to_csv("data/processed/transactions.csv", index=False)
    print("✅ CSV saved!")

    # Step 4: Save to MySQL
    print("🗄️ Saving to database...")
    try:
        save_to_db(df_clean, "transactions")
        print("✅ Data saved to DB!")
    except Exception as e:
        print("❌ DB Error:", e)

    print("🎉 PROCESS COMPLETED!")


# ================= RUN =================
if __name__ == "__main__":
    main()