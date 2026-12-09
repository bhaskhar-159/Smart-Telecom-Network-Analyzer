
import os
import psycopg

from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


def get_connection():

    try:
        connection = psycopg.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        print("Database connection successful!")

        return connection

    except psycopg.Error as error:

        print("Database connection failed!")
        print("Error:", error)

        return None

