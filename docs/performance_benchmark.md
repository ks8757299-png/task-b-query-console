# Performance Benchmark and Query Execution Analysis

## 1. Objective

The objective is to measure DuckDB query execution time against a 50-million-row transaction dataset for three date ranges.

## 2. Benchmark Configuration

- Dataset: 50 Million Transactions
- Query Engine: DuckDB
- Memory Limit: 2 GB
- Threads: 2
- Storage Format: Parquet
- Execution Mode: In-memory DuckDB connection

## 3. Benchmark Results

| Query Range | Transactions | Run 1 (seconds) | Run 2 (seconds) | Run 3 (seconds) | Run 4 (seconds) |
|---|---:|---:|---:|---:|---:|
| One Day | 53,484 | 16.664 | 0.811 | 1.179 | 1.220 |
| One Month | 1,644,396 | 0.829 | 0.853 | 1.053 | 1.452 |
| Full Period | 50,000,000 | 0.982 | 1.047 | 1.357 | 1.980 |

## 4. Observations

- The one-day query returned 53,484 transactions.
- The one-month query returned 1,644,396 transactions.
- The full-period query returned 50,000,000 transactions.
- The first one-day measurement was significantly higher than subsequent measurements.
- Initial file access and operating-system caching may explain this difference.
- Execution times vary with cache state, disk activity and system load.
- These measurements are not a perfectly controlled comparison because cache state was not reset between runs.

## 5. Date Partitioning

The dataset is stored in one Parquet file and is not partitioned by date.

Reorganizing the dataset into date-based partitions, such as year/month/day folders, could allow DuckDB to read only relevant partitions for date-filtered queries.

This can reduce unnecessary data scanning and improve daily and monthly query performance.

## 6. Partitioning Trade-offs

Advantages:
- Less unnecessary data scanning for date-filtered queries.
- Potentially faster daily and monthly queries.
- Better organization for time-based analytical workloads.

Disadvantages:
- Additional preprocessing is required.
- Many small files can increase file-management overhead.
- Full-period queries may still need to read all partitions.
- Partitioning requires additional storage organization and maintenance.

## 7. Conclusion

DuckDB successfully executed analytical queries against a 50-million-row Parquet dataset with a configured memory limit of 2 GB and two threads.

The benchmark demonstrates that DuckDB can query the dataset directly without a separate database server. Date-based partitioning is a possible optimization for workloads that frequently filter by transaction date.