import time
from pathlib import Path
import duckdb

DATA_FILE = Path(__file__).resolve().parent / "data" / "transactions_50M.parquet"

if not DATA_FILE.exists():
    raise FileNotFoundError(DATA_FILE)

data_path = DATA_FILE.as_posix()

con = duckdb.connect(":memory:")
con.execute("SET memory_limit = '2GB'")
con.execute("SET threads = 2")

benchmarks = [
    (
        "ONE DAY",
        f"""
        SELECT COUNT(*)
        FROM read_parquet('{data_path}')
        WHERE transaction_timestamp >= '2026-07-17 00:00:00'
          AND transaction_timestamp <  '2026-07-18 00:00:00'
        """
    ),
    (
        "ONE MONTH",
        f"""
        SELECT COUNT(*)
        FROM read_parquet('{data_path}')
        WHERE transaction_timestamp >= '2026-07-01 00:00:00'
          AND transaction_timestamp <  '2026-08-01 00:00:00'
        """
    ),
    (
        "FULL PERIOD",
        f"""
        SELECT COUNT(*)
        FROM read_parquet('{data_path}')
        WHERE transaction_timestamp >= '2024-01-01 00:00:00'
          AND transaction_timestamp <  '2026-08-01 00:00:00'
        """
    )
]

try:
    print("DUCKDB PERFORMANCE BENCHMARK")
    print("Dataset: 50 Million Transactions")
    print("Memory Limit: 2 GB")
    print("Threads: 2")

    for name, query in benchmarks:
        start = time.perf_counter()
        count = con.execute(query).fetchone()[0]
        elapsed = time.perf_counter() - start

        print(f"\n{name}")
        print("Transactions:", f"{count:,}")
        print("Execution Time:", f"{elapsed:.3f} seconds")

finally:
    con.close()
