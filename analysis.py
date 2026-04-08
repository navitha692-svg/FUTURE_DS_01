def revenue_by_product(df):
    return df.groupby('Product')['Sales'].sum().sort_values(ascending=False)

def sales_trend(df):
    return df.groupby('Date')['Sales'].sum()

def profit_by_category(df):
    return df.groupby('Category')['Profit'].sum()

def region_performance(df):
    return df.groupby('Region')['Profit'].sum()