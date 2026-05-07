import pandas as pd

def load_and_clean(filepath):
    df = pd.read_csv(filepath)

    # Drop duplicates
    df.drop_duplicates(inplace=True)

    # Fill or drop nulls
    df.dropna(subset=['Order_ID', 'Unit_Price_USD', 'Quantity'], inplace=True)

    # Convert date
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])

    # Ensure numeric types
    numeric_cols = ['Unit_Price_USD', 'Quantity', 'Discount_Pct',
                    'COGS_Pct', 'Shipping_Cost_USD']
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Derived columns
    df['Revenue'] = df['Unit_Price_USD'] * df['Quantity']
    df['Net_Revenue'] = df['Revenue'] * (1 - df['Discount_Pct'] / 100)
    df['COGS'] = df['Net_Revenue'] * df['COGS_Pct'] / 100
    df['Gross_Profit'] = df['Net_Revenue'] - df['COGS']
    df['Profit_Margin_Pct'] = (df['Gross_Profit'] / df['Net_Revenue'] * 100).round(2)

    return df