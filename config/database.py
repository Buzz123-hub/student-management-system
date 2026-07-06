"""
Database Configuration Module
Handles MySQL database connection and configuration
"""

import mysql.connector
from mysql.connector import Error

# Database Configuration
DATABASE_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'student_management_db'
}


class DatabaseConnection:
    """
    Handles database connection management
    """
    _connection = None

    @staticmethod
    def connect():
        """
        Establish database connection
        Returns: mysql.connector.MySQLConnection object
        """
        try:
            if DatabaseConnection._connection is None or not DatabaseConnection._connection.is_connected():
                DatabaseConnection._connection = mysql.connector.connect(**DATABASE_CONFIG)
                print("✓ Database connection successful!")
            return DatabaseConnection._connection
        except Error as err:
            if err.errno == 2003:
                print("✗ Error: Unable to connect to MySQL Server. Please check if MySQL is running.")
            elif err.errno == 1045:
                print("✗ Error: Access denied. Please check username and password.")
            elif err.errno == 1049:
                print("✗ Error: Unknown database. Please create the database first using schema.sql")
            else:
                print(f"✗ Database Error: {err}")
            return None

    @staticmethod
    def disconnect():
        """
        Close database connection
        """
        try:
            if DatabaseConnection._connection and DatabaseConnection._connection.is_connected():
                DatabaseConnection._connection.close()
                DatabaseConnection._connection = None
                print("✓ Database connection closed!")
        except Error as err:
            print(f"✗ Error closing connection: {err}")

    @staticmethod
    def get_cursor():
        """
        Get database cursor for executing queries
        Returns: mysql.connector.cursor.MySQLCursor object
        """
        try:
            connection = DatabaseConnection.connect()
            if connection:
                return connection.cursor(dictionary=True)
            return None
        except Error as err:
            print(f"✗ Error getting cursor: {err}")
            return None

    @staticmethod
    def execute_query(query, params=None):
        """
        Execute a query (INSERT, UPDATE, DELETE)
        Args:
            query (str): SQL query
            params (tuple): Query parameters
        Returns: Boolean indicating success
        """
        try:
            connection = DatabaseConnection.connect()
            if connection:
                cursor = connection.cursor()
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                connection.commit()
                cursor.close()
                return True
            return False
        except Error as err:
            print(f"✗ Query Execution Error: {err}")
            return False

    @staticmethod
    def fetch_query(query, params=None):
        """
        Execute a SELECT query and fetch results
        Args:
            query (str): SQL query
            params (tuple): Query parameters
        Returns: List of results as dictionaries
        """
        try:
            connection = DatabaseConnection.connect()
            if connection:
                cursor = connection.cursor(dictionary=True)
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                results = cursor.fetchall()
                cursor.close()
                return results
            return []
        except Error as err:
            print(f"✗ Query Fetch Error: {err}")
            return []

    @staticmethod
    def fetch_one(query, params=None):
        """
        Execute a SELECT query and fetch single result
        Args:
            query (str): SQL query
            params (tuple): Query parameters
        Returns: Single result as dictionary or None
        """
        try:
            connection = DatabaseConnection.connect()
            if connection:
                cursor = connection.cursor(dictionary=True)
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                result = cursor.fetchone()
                cursor.close()
                return result
            return None
        except Error as err:
            print(f"✗ Query Fetch Error: {err}")
            return None
