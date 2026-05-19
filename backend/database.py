import psycopg2
from psycopg2.extras import (
    RealDictCursor,
)  # to get results as dictionaries instead of tuples


def get_db_connection():
    try:
        # establish a connection to the PostgreSQL database
        conn = psycopg2.connect(
            host="localhost",
            database="product_management_system",
            user="postgres",
            password="lol",
            port="5432",
            cursor_factory=RealDictCursor,
        )
        return conn
    except Exception as e:
        raise RuntimeError("Failed to connect to database", str(e))
    finally:
        print("Database connection attempt finished.")
