import pandas as pd
import os

RAW_PATH = "data/raw/"
CLEAN_PATH = "data/clean/"

def clean_common(df):
    df.columns = [col.strip().lower() for col in df.columns]
    df = df.replace(['NULL', 'Null'], pd.NA)
    return df

def clean_profitandloss():
    df = pd.read_csv(os.path.join(RAW_PATH, "profitandloss.csv"))
    df = clean_common(df)

    df['year'] = df['year'].astype(str).str.replace("-", " ")

    numeric_cols = df.columns.drop(['company_id', 'year'])
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors='coerce')

    df['net_profit_margin'] = (df['net_profit'] / df['sales']) * 100
    df['expense_ratio'] = (df['expenses'] / df['sales']) * 100
    df['interest_coverage'] = df['operating_profit'] / df['interest']

    df.to_csv(os.path.join(CLEAN_PATH, "profitandloss_clean.csv"), index=False)
    print("✅ profitandloss cleaned")

def clean_balancesheet():
    df = pd.read_csv(os.path.join(RAW_PATH, "balancesheet.csv"))
    df = clean_common(df)

    df['year'] = df['year'].astype(str).str.replace("-", " ")

    numeric_cols = df.columns.drop(['company_id', 'year'])
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors='coerce')

    df['debt_to_equity'] = df['borrowings'] / (df['equity_capital'] + df['reserves'])

    df.to_csv(os.path.join(CLEAN_PATH, "balancesheet_clean.csv"), index=False)
    print("✅ balancesheet cleaned")

def clean_cashflow():
    df = pd.read_csv(os.path.join(RAW_PATH, "cashflow.csv"))
    df = clean_common(df)

    df['year'] = df['year'].astype(str).str.replace("-", " ")

    numeric_cols = df.columns.drop(['company_id', 'year'])
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors='coerce')

    df['free_cash_flow'] = df['operating_activity'] + df['investing_activity']

    df.to_csv(os.path.join(CLEAN_PATH, "cashflow_clean.csv"), index=False)
    print("✅ cashflow cleaned")

def clean_companies():
    df = pd.read_csv(os.path.join(RAW_PATH, "companies.csv"))
    df = clean_common(df)

    df.to_csv(os.path.join(CLEAN_PATH, "companies_clean.csv"), index=False)
    print("✅ companies cleaned")

def clean_analysis():
    df = pd.read_csv(os.path.join(RAW_PATH, "analysis.csv"))
    df = clean_common(df)

    df.to_csv(os.path.join(CLEAN_PATH, "analysis_clean.csv"), index=False)
    print("✅ analysis cleaned")

def clean_prosandcons():
    df = pd.read_csv(os.path.join(RAW_PATH, "prosandcons.csv"))
    df = clean_common(df)

    df.to_csv(os.path.join(CLEAN_PATH, "prosandcons_clean.csv"), index=False)
    print("✅ prosandcons cleaned")

def clean_documents():
    df = pd.read_csv(os.path.join(RAW_PATH, "documents.csv"))
    df = clean_common(df)

    df.to_csv(os.path.join(CLEAN_PATH, "documents_clean.csv"), index=False)
    print("✅ documents cleaned")

def run():
    clean_profitandloss()
    clean_balancesheet()
    clean_cashflow()
    clean_companies()
    clean_analysis()
    clean_prosandcons()
    clean_documents()

if __name__ == "__main__":
    run()