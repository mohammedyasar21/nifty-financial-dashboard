import pandas as pd
import os

INPUT_PATH = "data/raw/"
OUTPUT_PATH = "data/raw/"

files = [
    "companies.xlsx",
    "profitandloss.xlsx",
    "balancesheet.xlsx",
    "cashflow.xlsx",
    "analysis.xlsx",
    "prosandcons.xlsx",
    "documents.xlsx"
]

def process_file(file):
    path = os.path.join(INPUT_PATH, file)

    # skip first row (important)
    df = pd.read_excel(path, skiprows=1)

    # remove completely empty columns
    df = df.dropna(axis=1, how='all')

    # clean column names
    df.columns = [str(col).strip().lower() for col in df.columns]

    return df

def run():
    for file in files:
        try:
            df = process_file(file)

            csv_name = file.replace(".xlsx", ".csv")
            output_path = os.path.join(OUTPUT_PATH, csv_name)

            df.to_csv(output_path, index=False)

            print(f"\n✅ {file} converted")
            print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

        except Exception as e:
            print(f"\n❌ Error in {file}: {e}")

if __name__ == "__main__":
    run()