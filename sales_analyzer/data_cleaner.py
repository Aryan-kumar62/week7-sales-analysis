def clean_data(df):

    print("\nCleaning Data...")

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    print(f"Removed {before - after} duplicate rows")

    df = df.fillna(0)

    return df