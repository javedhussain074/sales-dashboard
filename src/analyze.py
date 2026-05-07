def revenue_by_category(df):
    return df.groupby('Category')['Net_Revenue'].sum().sort_values(ascending=False)

def revenue_by_region(df):
    return df.groupby('Region')['Net_Revenue'].sum().sort_values(ascending=False)

def monthly_trend(df):
    return df.groupby(df['Order_Date'].dt.to_period('M'))['Net_Revenue'].sum()

def top_products(df, n=10):
    return df.groupby('Product')['Net_Revenue'].sum().sort_values(ascending=False).head(n)

def top_sales_reps(df, n=10):
    return df.groupby('Sales_Rep')['Net_Revenue'].sum().sort_values(ascending=False).head(n)

def kpis(df):
    return {
        'Total Revenue':    f"${df['Revenue'].sum():,.0f}",
        'Net Revenue':      f"${df['Net_Revenue'].sum():,.0f}",
        'Gross Profit':     f"${df['Gross_Profit'].sum():,.0f}",
        'Avg Order Value':  f"${df['Net_Revenue'].mean():,.2f}",
        'Total Orders':     len(df),
        'Avg Margin %':     f"{df['Profit_Margin_Pct'].mean():.1f}%",
    }