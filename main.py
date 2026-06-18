from sales_analyzer.data_loader import load_data
from sales_analyzer.data_cleaner import clean_data
from sales_analyzer.analyzer import (
    basic_statistics,
    top_categories
)
from sales_analyzer.visualizer import sales_chart
from sales_analyzer.reporter import generate_report


def main():

    print("=" * 50)
    print(" SALES DATA ANALYSIS DASHBOARD ")
    print("=" * 50)

    file_path = "data/raw/sales_data.csv"

    df = load_data(file_path)

    if df is None:
        return

    df = clean_data(df)

    basic_statistics(df)

    top_categories(df)

    sales_chart(df)

    generate_report(df)

    print("\nAnalysis Completed Successfully!")


if __name__ == "__main__":
    main()