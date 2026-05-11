import pandas as pd
from sqlalchemy import create_engine

# change password here
engine = create_engine("postgresql://postgres:786@localhost:5432/nifty100")

files = {
    "fact_profit_loss": "data/clean/profitandloss_clean.csv",
    "fact_balance_sheet": "data/clean/balancesheet_clean.csv",
    "fact_cash_flow": "data/clean/cashflow_clean.csv",
    "dim_companies": "data/clean/companies_clean.csv",
    "fact_analysis": "data/clean/analysis_clean.csv",
    "fact_pros_cons": "data/clean/prosandcons_clean.csv",
    "fact_documents": "data/clean/documents_clean.csv"
}

for table, path in files.items():
    try:
        df = pd.read_csv(path)
        df.to_sql(table, engine, if_exists="replace", index=False)
        print(f"{table} loaded successfully")
    except Exception as e:
        print(f"Error in {table}: {e}")

print("ALL TABLES LOADED")