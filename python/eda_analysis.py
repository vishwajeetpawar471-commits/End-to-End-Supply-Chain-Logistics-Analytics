
import pandas as pd
from mysql_connection import get_connection

print("=" * 50)
print("SUPPLY CHAIN - PYTHON EDA")
print("=" * 50)

connection = None

try:
    # STEP 1: Connect to MySQL
    connection = get_connection()
    print("\nMySQL connection successful!")

    # STEP 2: Load cleaned data
    query = "SELECT * FROM supply_chain_cleaned"

    df = pd.read_sql_query(query, connection)

    print("\nSTEP 1: DATASET OVERVIEW")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    # STEP 3: Display columns
    print("\nSTEP 2: COLUMN NAMES")
    print(df.columns.tolist())

    # STEP 4: Display first five records
    print("\nSTEP 3: FIRST FIVE RECORDS")
    print(df.head())

    # STEP 5: Data types
    print("\nSTEP 4: DATA TYPES")
    print(df.dtypes)

    # STEP 6: Missing values
    print("\nSTEP 5: MISSING VALUES")
    print(df.isnull().sum()[df.isnull().sum() > 0])

    # STEP 7: Duplicate records
    print("\nSTEP 6: DUPLICATE RECORDS")
    print("Duplicates:", df.duplicated().sum())

    # STEP 8: Numerical summary
    print("\nSTEP 7: NUMERICAL SUMMARY")
    print(df.describe())

    # STEP 9: Delivery status analysis
    print("\nSTEP 8: DELIVERY STATUS")
    print(df["delivery_status"].value_counts())

    print("\n" + "=" * 50)
    print("PYTHON EDA COMPLETED SUCCESSFULLY")
    print("=" * 50)

except Exception as error:
    print("\nError:", error)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("\nMySQL connection closed.")
