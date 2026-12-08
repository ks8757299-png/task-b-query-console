import time
from pathlib import Path

import duckdb
import streamlit as st

# Project configuration
PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "data" / "transactions_50M.parquet"

MEMORY_LIMIT = "2GB"
THREADS = 2

st.set_page_config(
    page_title="Transaction SQL Query Console",
    page_icon="📊",
    layout="wide"
)

st.title("Transaction SQL Query Console")
st.write(
    "Run read-only SQL SELECT queries against the "
    "50-million-row Parquet transaction dataset using DuckDB."
)

st.sidebar.header("Query Engine Settings")
st.sidebar.write(f"**Engine:** DuckDB {duckdb.__version__}")
st.sidebar.write(f"**Memory limit:** {MEMORY_LIMIT}")
st.sidebar.write(f"**Threads:** {THREADS}")
st.sidebar.write("**Mode:** Read-only SQL queries")

st.sidebar.info(
    "Only one SELECT statement is allowed per execution. "
    "Data-changing statements and multiple statements are blocked."
)

if not DATA_FILE.exists():
    st.error(f"Dataset not found: {DATA_FILE}")
    st.stop()

default_query = """SELECT
    status,
    COUNT(*) AS transaction_count
FROM read_parquet('data/transactions_50M.parquet')
GROUP BY status
ORDER BY transaction_count DESC;
"""

st.subheader("SQL Query Editor")

query = st.text_area(
    "Enter your SQL query",
    value=default_query,
    height=220
)

run_query = st.button("Run Query", type="primary")

if run_query:
    if not query.strip():
        st.warning("Please enter a SQL query.")
        st.stop()

    try:
        # Parse SQL before execution.
        statements = duckdb.extract_statements(query)

        # Exactly one SQL statement is required.
        if len(statements) != 1:
            st.error(
                "Query rejected: exactly one SQL statement is allowed."
            )
            st.stop()

        # Only SELECT statements are permitted.
        if statements[0].type != duckdb.StatementType.SELECT:
            st.error(
                "Query rejected: only SELECT statements are allowed."
            )
            st.stop()

        # Create an in-memory DuckDB connection.
        con = duckdb.connect(":memory:")

        try:
            con.execute(f"SET memory_limit = '{MEMORY_LIMIT}'")
            con.execute(f"SET threads = {THREADS}")

            start_time = time.perf_counter()

            result = con.execute(query).fetchdf()

            execution_time = time.perf_counter() - start_time

            st.success("Query executed successfully!")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Execution Time", f"{execution_time:.3f} seconds")

            with col2:
                st.metric("Rows Returned", f"{len(result):,}")

            st.subheader("Query Results")
            st.dataframe(
                result,
                width='stretch',
                hide_index=True
            )

        finally:
            con.close()

    except Exception as error:
        st.error(f"Query execution failed: {error}")

st.divider()
st.caption(
    "Powered by Streamlit and DuckDB | "
    "Dataset: FreeFinancialTransactions50M"
)
