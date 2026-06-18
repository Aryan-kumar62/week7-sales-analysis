# 📊 Sales Data Analysis Dashboard

## Project Description

The Sales Data Analysis Dashboard is a Python-based data analysis project developed as part of **Week 7: Data Analysis & Visualization**.

This application analyzes sales data stored in CSV format and generates meaningful business insights using Python data analysis libraries. The project demonstrates data loading, cleaning, analysis, reporting, and visualization techniques using Pandas, NumPy, and Matplotlib.

The dashboard helps identify sales trends, top-performing categories, and overall business performance through automated reports and charts.

---

# Project Objectives

The main objectives of this project are:

- Learn data analysis using Pandas
- Practice working with CSV datasets
- Clean and process real-world data
- Generate business reports
- Create visualizations using Matplotlib
- Apply data-driven decision making
- Build a complete analysis workflow

---

# Technologies Used

- Python 3
- Pandas
- NumPy
- Matplotlib
- OpenPyXL
- Jupyter Notebook
- Git
- GitHub
- Visual Studio Code

---

# Features

## Data Loading

- Load sales data from CSV files
- Display dataset information
- Verify file integrity

## Data Cleaning

- Remove duplicate records
- Handle missing values
- Prepare data for analysis

## Sales Analysis

- Calculate total sales
- Calculate average sales
- Analyze category performance
- Generate business insights

## Data Visualization

- Category-wise sales charts
- Graphical representation of data
- Export chart images

## Report Generation

- Generate automated text reports
- Store reports in project directory
- Summarize business performance

---

# Project Structure

```text
week7-sales-analysis/
│
├── sales_analyzer/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaner.py
│   ├── analyzer.py
│   ├── visualizer.py
│   └── reporter.py
│
├── notebooks/
│   ├── exploration.ipynb
│   └── analysis.ipynb
│
├── data/
│   ├── raw/
│   │   └── sales_data.csv
│   ├── processed/
│   └── reports/
│
├── tests/
│
├── requirements.txt
├── README.md
├── .gitignore
└── main.py
```

---

# Dataset Information

The dataset contains sales transaction records with the following fields:

| Column       | Description             |
| ------------ | ----------------------- |
| order_id     | Unique order identifier |
| order_date   | Order date              |
| customer_id  | Customer identifier     |
| product_id   | Product identifier      |
| category     | Product category        |
| quantity     | Quantity sold           |
| total_amount | Total sale value        |

---

# How to Run

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python main.py
```

---

# Sample Output

```text
==================================================
 SALES DATA ANALYSIS DASHBOARD
==================================================

Data loaded successfully!
Rows: 10
Columns: 7

Cleaning Data...
Removed 0 duplicate rows

SALES STATISTICS
------------------------------
Total Sales : $3270
Average Sale: $327.00

TOP CATEGORIES
------------------------------
Electronics    2100
Sports          400
Home            320
Clothing        300
Books           150

Chart saved successfully!
Report Generated Successfully!

Analysis Completed Successfully!
```

---

# Generated Outputs

The application automatically creates:

## Report File

```text
data/reports/sales_report.txt
```

Contains:

- Total Sales
- Average Sales
- Total Orders

---

## Chart File

```text
data/reports/category_sales.png
```

Contains:

- Category-wise sales visualization

---

# Modules Overview

## data_loader.py

Responsible for:

- Reading CSV files
- Loading data into Pandas DataFrame

---

## data_cleaner.py

Responsible for:

- Removing duplicates
- Handling missing values

---

## analyzer.py

Responsible for:

- Statistical calculations
- Category analysis
- Business insights

---

## visualizer.py

Responsible for:

- Creating charts
- Saving visual reports

---

## reporter.py

Responsible for:

- Generating text reports
- Exporting analysis summaries

---

# Testing

## Test Case 1 – Load Data

Input:

```text
sales_data.csv
```

Expected Result:

```text
Dataset loaded successfully.
```

✅ Passed

---

## Test Case 2 – Clean Data

Expected Result:

```text
Duplicate rows removed.
```

✅ Passed

---

## Test Case 3 – Generate Statistics

Expected Result:

```text
Displays total and average sales.
```

✅ Passed

---

## Test Case 4 – Create Chart

Expected Result:

```text
category_sales.png generated.
```

✅ Passed

---

## Test Case 5 – Generate Report

Expected Result:

```text
sales_report.txt created.
```

✅ Passed

---

# Screenshots

## Program Execution

![Program Output](output1.png)

---

## Sales Chart

![Sales Chart](output2.png)

---

## Generated Report

![Report Output](validation.png)

---

# Learning Outcomes

Through this project, I learned:

- Data analysis using Pandas
- Data cleaning techniques
- Business reporting
- Data visualization using Matplotlib
- Working with CSV datasets
- Python project organization
- Real-world data processing
- GitHub project management

---

# Challenges & Solutions

## Challenge

Handling missing and duplicate records.

### Solution

Implemented data cleaning functions using Pandas.

---

## Challenge

Generating meaningful visualizations.

### Solution

Used Matplotlib to create category-wise sales charts.

---

## Challenge

Organizing analysis workflow.

### Solution

Created separate modules for loading, cleaning, analyzing, visualizing, and reporting.

---

# Conclusion

The Sales Data Analysis Dashboard successfully demonstrates the complete data analysis lifecycle, including data loading, cleaning, processing, visualization, and reporting. This project strengthened my understanding of Python data analysis tools and provided practical experience in transforming raw data into meaningful business insights.
