def clean_data(df):
    # Convert Date column
    df['Date'] = pd.to_datetime(df['Date'])

    # Remove missing values
    df = df.dropna()

    return df