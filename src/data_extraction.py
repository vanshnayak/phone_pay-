import os
import json
import pandas as pd

def read_json_files(base_path):
    data_list = []

    for root, dirs, files in os.walk(base_path):
        for file in files:
            if file.endswith(".json"):
                file_path = os.path.join(root, file)

                with open(file_path, 'r') as f:
                    data = json.load(f)

                    # metadata extract
                    parts = file_path.split(os.sep)
                    
                    try:
                        state = parts[-3]
                        year = parts[-2]
                        quarter = file.replace(".json", "")
                    except:
                        continue

                    data_list.append({
                        "state": state,
                        "year": year,
                        "quarter": quarter,
                        "data": data
                    })

    return pd.DataFrame(data_list)


if __name__ == "__main__":
    df = read_json_files("data/raw/aggregated/transaction")
    print(df.head())