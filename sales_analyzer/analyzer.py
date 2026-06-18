import pandas as pd

def basic_statistics(df):

    print("\nSALES STATISTICS")
    print("-" * 30)

    total_sales = df["total_amount"].sum()
    average_sale = df["total_amount"].mean()

    print(f"Total Sales : ${total_sales}")
    print(f"Average Sale: ${average_sale:.2f}")

    return total_sales, average_sale


def top_categories(df):

    print("\nTOP CATEGORIES")
    print("-" * 30)

    result = df.groupby("category")["total_amount"].sum()

    result = result.sort_values(ascending=False)

    print(result)

    return result