import os

def generate_report(df):

    os.makedirs("data/reports", exist_ok=True)

    total_sales = df["total_amount"].sum()
    avg_sale = df["total_amount"].mean()

    report = f"""
SALES ANALYSIS REPORT
=====================

Total Sales : ${total_sales}
Average Sale : ${avg_sale:.2f}
Total Orders : {len(df)}
"""

    report_path = os.path.join(
        "data",
        "reports",
        "sales_report.txt"
    )

    with open(report_path, "w") as file:
        file.write(report)

    print("Report Generated Successfully!")