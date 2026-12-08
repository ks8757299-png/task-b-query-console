# Data Study and Assumptions

## 1. Dataset Overview

Dataset Name: FreeFinancialTransactions50M

Source: https://huggingface.co/datasets/ziadatalabs/FreeFinancialTransactions50M

File: data/transactions_50M.parquet

Format: Apache Parquet

Total Records: 50,000,000

Dataset Period: 2024-01-01 to 2026-07-31

The dataset contains synthetic financial transaction records.

## 2. Dataset Schema

| Column | Data Type | Description |
|---|---|---|
| transaction_id | VARCHAR | Unique transaction identifier |
| account_id | VARCHAR | Account identifier |
| transaction_type | VARCHAR | Type of financial transaction |
| amount | DOUBLE | Transaction amount |
| currency | VARCHAR | Transaction currency |
| merchant_category | VARCHAR | Merchant category |
| balance_after | DOUBLE | Account balance after transaction |
| transaction_timestamp | VARCHAR | Transaction date and time |
| status | VARCHAR | Transaction status |

## 3. Data Quality Observations

- Total records: 50,000,000
- Row groups: 50
- Invalid timestamps: 0
- Null transaction IDs: 0
- Null account IDs: 0
- Null amounts: 0
- Timestamp format: YYYY-MM-DD HH:MM:SS
- Six currencies and 14 merchant categories.
- Four statuses: completed, pending, failed and reversed.

## 4. Business Query Assumptions

1. Successful transactions have status = 'completed'.
2. Failed transactions have status = 'failed'.
3. An active account has at least one transaction during a particular month.
4. Monthly active accounts use COUNT(DISTINCT account_id).
5. Failure rate = failed transactions / total transactions * 100.
6. Daily transaction count includes all statuses.
7. July 2026 is selected as the latest complete month.
8. transaction_timestamp is stored as VARCHAR and converted to TIMESTAMP when required.
9. No currency conversion is applied because the dataset contains multiple currencies.
10. Top accounts are ranked by the sum of successful transaction amounts without currency normalization.

## 5. Storage Observation

The dataset is stored in one large Parquet file and is not organized into date-based partitions.

DuckDB reads the Parquet file directly without requiring a separate database server.
