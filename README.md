
# Task B – Query Console over a Large Transaction File

## 1. Project Overview

This project implements an interactive SQL query console using Streamlit and DuckDB to analyze a large financial transaction dataset containing 50 million records.

Users can enter SQL SELECT queries, execute them against a Parquet file and view the results through a web-based interface.

The application runs locally and does not require a separate database server.

## 2. Objectives

- Build an interactive SQL query console using Streamlit.
- Query a large Parquet dataset using DuckDB.
- Support user-defined read-only SQL queries.
- Display query results and execution time.
- Apply a fixed memory limit.
- Answer five predefined business questions.
- Benchmark query performance for different date ranges.

## 3. Dataset Details

Dataset: FreeFinancialTransactions50M

Source: https://huggingface.co/datasets/ziadatalabs/FreeFinancialTransactions50M

File: `data/transactions_50M.parquet`

Format: Apache Parquet

Total Records: 50,000,000

Dataset Period: 2024-01-01 to 2026-07-31

The dataset contains transaction identifiers, account information, transaction types, amounts, currencies, merchant categories, timestamps and transaction statuses.

## 4. Technologies Used

- Python 3
- Streamlit 1.65.0
- DuckDB 1.5.6
- PyArrow 25.0.1
- Pandas 2.3.3
- Apache Parquet

## 5. Project Structure

```text
task-b-query-console/
├── app.py
├── benchmark.py
├── benchmark_results.txt
├── README.md
├── data/
│   └── transactions_50M.parquet
├── docs/
│   ├── data_assumptions.md
│   └── performance_benchmark.md
├── queries/
│   └── business_questions.sql
├── screenshots/
│   ├── 01_Dataset_Schema_and_Sample.png
│   ├── 02_Dataset_Profiling_Results.png
│   ├── 03_Data_Study_and_Assumptions.png
│   ├── 04_Streamlit_Query_Console.png
│   ├── 05_Delete_Query_Blocked.png
│   ├── 06_Multiple_Statements_Blocked.png
│   ├── 07_Performance_Benchmark.png
│   ├── 08_Q1_Successful_Transactions.png
│   ├── 09_Q2_Monthly_Active_Accounts.png
│   ├── 10_Q3_Failure_Rate_by_Category.png
│   ├── 11_Q4_Top_10_Accounts.png
│   └── 12_Q5_Daily_Transaction_Count.png
└── .venv/
```

## 6. Setup and Installation

Open a terminal and navigate to the project directory:

```bash
cd ~/task-b-query-console
```

Create a virtual environment if it does not already exist:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install the required packages:

```bash
pip install duckdb streamlit pyarrow pandas
```

The dataset must be available at:

```text
data/transactions_50M.parquet
```

## 7. Run the Application

Start the Streamlit application:

```bash
./.venv/bin/streamlit run app.py
```

Open the following URL in a browser:

```text
http://localhost:8501
```

Enter a SQL SELECT query in the query editor and click the Run Query button.

The application displays the query result and execution time.

## 8. Query Console Features

- Interactive SQL editor.
- User-defined SELECT queries.
- Run Query button.
- Tabular query result display.
- Query execution time measurement.
- DuckDB memory limit: 2 GB.
- DuckDB thread configuration: 2 threads.
- Exactly one SQL statement is allowed per execution.
- Only SELECT statements are permitted.
- DELETE, CREATE and other non-SELECT statements are rejected.
- Multiple SQL statements are rejected.

## 9. Business Questions

Five business queries are available in `queries/business_questions.sql`.

1. Count successful transactions in a given month and calculate total transaction value, grouped by currency.
2. Calculate the number of active accounts in each month across the complete dataset.
3. Calculate the failure rate for each merchant category.
4. Find the top 10 accounts by total successful transaction value.
5. Calculate daily transaction counts for a selected month.

The selected month for month-specific queries is July 2026.

## 10. Performance Benchmark

Run the benchmark using:

```bash
./.venv/bin/python benchmark.py
```

The benchmark measures:

- One-day transaction count.
- One-month transaction count.
- Full-period transaction count.

Configuration:

- Dataset size: 50 million records.
- Memory limit: 2 GB.
- Threads: 2.

Detailed results and analysis are available in:

- `benchmark_results.txt`
- `docs/performance_benchmark.md`

## 11. Data Assumptions

Data profiling results, schema details and business assumptions are documented in:

`docs/data_assumptions.md`

Important assumptions include:

- Successful status is `completed`.
- Failed status is `failed`.
- An active account has at least one transaction in a month.
- Failure rate is calculated as failed transactions divided by total transactions multiplied by 100.
- No currency conversion is applied.

## 12. Screenshots

The `screenshots/` directory contains evidence of:

- Dataset schema and sample records.
- Dataset profiling.
- Data assumptions.
- Streamlit query console.
- Rejection of DELETE queries.
- Rejection of multiple SQL statements.
- Performance benchmark results.
- Q1: Successful transactions and total value by currency.
- Q2: Monthly active accounts across the full dataset period.
- Q3: Failure rate by merchant category.
- Q4: Top 10 accounts by successful transaction value.
- Q5: Daily transaction counts for July 2026.

## 13. Conclusion

The project successfully demonstrates interactive SQL analytics over a 50-million-row Parquet dataset using DuckDB and Streamlit.

It provides a read-only query interface, executes predefined business questions, measures query execution time and demonstrates performance considerations for large analytical datasets.
