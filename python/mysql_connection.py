import mysql.connector
from getpass import getpass


def get_connection():
    password = getpass("Enter your MySQL password: ")

    connection = mysql.connector.connect(
        host="127.0.0.1",
        user="supply_user",
        password=password,
        database="supply_chain_db",
        port=3306
    )

    return connection


if __name__ == "__main__":
    try:
        connection = get_connection()

        print("Successfully connected to MySQL!")
        print("Database:", connection.database)

        connection.close()

    except mysql.connector.Error as error:
        print("Connection failed:", error)
        