import pandas as pd
from pathlib import Path
from mysql_connection import get_connection

# Dataset path
file_path = Path("data/processed/supply_chain_cleaned.csv")

connection = None

try:
    connection = get_connection()
    print("MySQL connection successful!")

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    # Read CSV in chunks
    chunksize = 5000
    total_rows = 0
    first_chunk = True

    for df in pd.read_csv(
        file_path,
        dtype=str,
        keep_default_na=False,
        chunksize=chunksize
    ):

        # Create table on first batch
        if first_chunk:
            columns = []

            for col in df.columns:
                safe_col = col.replace("`", "``")
                columns.append(f"`{safe_col}` LONGTEXT")

            create_sql = f"""
                CREATE TABLE IF NOT EXISTS supply_chain_raw (
                    {', '.join(columns)}
                )
            """

            cursor = connection.cursor()

            # Rebuild table for a fresh import
            cursor.execute("DROP TABLE IF EXISTS supply_chain_raw")
            cursor.execute(create_sql)
            connection.commit()

            first_chunk = False

        # Insert records
        columns_sql = ", ".join(
            f"`{col.replace('`', '``')}`"
            for col in df.columns
        )

        placeholders = ", ".join(
            ["%s"] * len(df.columns)
        )

        insert_sql = f"""
            INSERT INTO supply_chain_raw
            ({columns_sql})
            VALUES ({placeholders})
        """

        cursor = connection.cursor()

        cursor.executemany(
            insert_sql,
            df.itertuples(index=False, name=None)
        )

        connection.commit()

        total_rows += len(df)

        print(f"Imported {total_rows:,} records")

    # Verify
    cursor.execute(
        "SELECT COUNT(*) FROM supply_chain_raw"
    )

    db_rows = cursor.fetchone()[0]

    print("\nIMPORT COMPLETED!")
    print("CSV rows:", total_rows)
    print("MySQL rows:", db_rows)

    if total_rows == db_rows:
        print("SUCCESS: All records imported!")

except Exception as error:
    print("Import failed:", error)

finally:
    if connection and connection.is_connected():
        connection.close()
