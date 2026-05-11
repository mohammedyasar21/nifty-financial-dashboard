import pandas as pd
from sqlalchemy import create_engine

# connect to PostgreSQL (change password if needed)
engine = create_engine("postgresql://postgres:786@localhost:5432/nifty100")

# load cleaned CSV file
df = pd.read_csv("data/clean/profitandloss_clean.csv")

# push data into database table
df.to_sql("fact_profit_loss", engine, if_exists="replace", index=False)

print("Data loaded successfully")