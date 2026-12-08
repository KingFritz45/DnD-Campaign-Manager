
"""
D&D Campaign Manager
Database Connection Module

Manages connections between the Python application
and the Microsoft SQL Server database.
"""

from contextlib import closing

import pyodbc


class Database:
    """Manages SQL Server database connections."""

    def __init__(
        self,
        server: str = "localhost",
        database: str = "DnDCampaignDB",
        driver: str = "ODBC Driver 18 for SQL Server"
    ):
        self.server = server
        self.database = database
        self.driver = driver

    def connect(self) -> pyodbc.Connection:
        """Create and return a SQL Server database connection."""

        connection_string = (
            f"DRIVER={{{self.driver}}};"
            f"SERVER={self.server};"
            f"DATABASE={self.database};"
            "Trusted_Connection=yes;"
            "Encrypt=yes;"
            "TrustServerCertificate=yes;"
        )

        return pyodbc.connect(connection_string, timeout=5)

    def test_connection(self) -> bool:
        """Verify that the database is accessible."""

        try:
            with closing(self.connect()) as connection:
                with closing(connection.cursor()) as cursor:

                    cursor.execute("SELECT DB_NAME()")
                    result = cursor.fetchone()

                    print("Database connection successful!")
                    print(f"Server: {self.server}")
                    print(f"Database: {result[0]}")
                    print(f"Driver: {self.driver}")

                    return True

        except pyodbc.Error as error:
            print("Database connection failed.")
            print(f"Error: {error}")

            return False


# Run a connection test when this file is executed directly.
if __name__ == "__main__":
    db = Database()

    print("=" * 50)
    print("D&D CAMPAIGN MANAGER")
    print("Database Connection Test")
    print("=" * 50)

    db.test_connection()

    print("=" * 50)
