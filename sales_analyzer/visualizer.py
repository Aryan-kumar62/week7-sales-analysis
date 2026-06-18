import os
import matplotlib.pyplot as plt

def sales_chart(df):

    category_sales = (
        df.groupby("category")["total_amount"]
        .sum()
    )

    os.makedirs("data/reports", exist_ok=True)

    plt.figure(figsize=(8, 5))

    category_sales.plot(kind="bar")

    plt.title("Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            "data",
            "reports",
            "category_sales.png"
        )
    )

    print("Chart saved successfully!")