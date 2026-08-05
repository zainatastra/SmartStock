from mysql.connector import Error, MySQLConnection
from mysql.connector.pooling import MySQLConnectionPool

from app.config.settings import Settings


class Database:
    _pool: MySQLConnectionPool | None = None

    @classmethod
    def initialize(cls) -> None:
        if cls._pool is not None:
            return

        cls._pool = MySQLConnectionPool(
            pool_name="smartstock_pool",
            pool_size=5,
            host=Settings.DB_HOST,
            port=Settings.DB_PORT,
            database=Settings.DB_NAME,
            user=Settings.DB_USER,
            password=Settings.DB_PASSWORD,
            autocommit=False,
        )

    @classmethod
    def get_connection(cls) -> MySQLConnection:
        if cls._pool is None:
            cls.initialize()

        if cls._pool is None:
            raise ConnectionError("Database pool could not be initialized.")

        return cls._pool.get_connection()

    @classmethod
    def test_connection(cls) -> bool:
        connection = None

        try:
            connection = cls.get_connection()
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE()")
            database_name = cursor.fetchone()[0]
            cursor.close()

            print(f"Connected successfully to: {database_name}")
            return True

        except Error as error:
            print(f"Database connection failed: {error}")
            return False

        finally:
            if connection is not None and connection.is_connected():
                connection.close()