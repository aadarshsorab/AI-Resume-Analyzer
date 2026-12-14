
import os
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from database.db import get_db_connection

connection = None

try:
    connection = get_db_connection()

    print("MySQL Database Connected Successfully!")
    print("Database:", connection.database)

except Exception as error:
    print("Connection test failed:", error)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("Database connection closed.")
