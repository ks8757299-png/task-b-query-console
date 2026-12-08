-- Task B2: Business Questions
-- Dataset: data/transactions_50M.parquet
-- Selected month: July 2026
-- Timestamp column is stored as VARCHAR and is cast to TIMESTAMP.
-- Amounts in different currencies are not converted into a common currency.

-- ============================================================
-- Q1. Count successful transactions in July 2026
--     and calculate total value separately for each currency.
-- ============================================================

SELECT
    currency,
    COUNT(*) AS successful_transaction_count,
    ROUND(SUM(amount), 2) AS total_transaction_value
FROM read_parquet('data/transactions_50M.parquet')
WHERE status = 'completed'
  AND TRY_CAST(transaction_timestamp AS TIMESTAMP) >= TIMESTAMP '2026-07-01 00:00:00'
  AND TRY_CAST(transaction_timestamp AS TIMESTAMP) <  TIMESTAMP '2026-08-01 00:00:00'
GROUP BY currency
ORDER BY currency;


-- ============================================================
-- Q2. Count distinct active accounts in each month
--     across the complete dataset period.
-- ============================================================

SELECT
    DATE_TRUNC(
        'month',
        TRY_CAST(transaction_timestamp AS TIMESTAMP)
    ) AS transaction_month,
    COUNT(DISTINCT account_id) AS active_accounts
FROM read_parquet('data/transactions_50M.parquet')
GROUP BY transaction_month
ORDER BY transaction_month;


-- ============================================================
-- Q3. Calculate failure rate for each merchant category.
--     Failure rate = failed transactions / total transactions * 100.
-- ============================================================

SELECT
    merchant_category,
    COUNT(*) AS total_transactions,
    SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END) AS failed_transactions,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS failure_rate_percentage
FROM read_parquet('data/transactions_50M.parquet')
GROUP BY merchant_category
ORDER BY failure_rate_percentage DESC;


-- ============================================================
-- Q4. Find the top 10 accounts by total successful
--     transaction amount across the complete dataset.
--     Amounts are raw sums and are not currency-normalized.
-- ============================================================

SELECT
    account_id,
    COUNT(*) AS successful_transaction_count,
    ROUND(SUM(amount), 2) AS total_successful_transaction_value
FROM read_parquet('data/transactions_50M.parquet')
WHERE status = 'completed'
GROUP BY account_id
ORDER BY total_successful_transaction_value DESC
LIMIT 10;


-- ============================================================
-- Q5. Count transactions per day in July 2026.
--     Includes all transaction statuses.
-- ============================================================

SELECT
    CAST(
        TRY_CAST(transaction_timestamp AS TIMESTAMP) AS DATE
    ) AS transaction_date,
    COUNT(*) AS daily_transaction_count
FROM read_parquet('data/transactions_50M.parquet')
WHERE TRY_CAST(transaction_timestamp AS TIMESTAMP) >= TIMESTAMP '2026-07-01 00:00:00'
  AND TRY_CAST(transaction_timestamp AS TIMESTAMP) <  TIMESTAMP '2026-08-01 00:00:00'
GROUP BY transaction_date
ORDER BY transaction_date;
