
from database.connection import get_connection


def main():
    connection = get_connection()

    if connection is None:
        print("Unable to connect to the database.")
        return

    try:
        with connection.cursor() as cursor:

            # Execute SQL query from Python
            cursor.execute(
                "SELECT device_id, device_name, device_type, status FROM devices"
            )

            # Retrieve records
            devices = cursor.fetchall()

            print("\nNetwork Devices")
            print("-----------------------------")

            for device in devices:
                print(device)

    except Exception as error:
        print("Query execution failed:", error)

    finally:
        connection.close()
        print("\nDatabase connection closed.")


if __name__ == "__main__":
    main()
