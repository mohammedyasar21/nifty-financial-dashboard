import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://postgres:786@localhost:5432/nifty100"
)

tables = {
    "balancesheet_clean.csv": "fact_balance_sheet",
    "cashflow_clean.csv": "fact_cash_flow",
    "analysis_clean.csv": "fact_analysis",
    "prosandcons_clean.csv": "fact_pros_cons",
    "documents_clean.csv": "fact_documents"
}

for file_name, table_name in tables.items():

    path = f"data/clean/{file_name}"

    df = pd.read_csv(path)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"✅ Loaded {table_name}")