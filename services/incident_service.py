from database.connection import get_connection
from models.incident import Incident


def create_incident(
    device_id,
    severity,
    description,
    impact_count
):
    connection = get_connection()

    if connection is None:
        return None

    try:
        with connection.cursor() as cursor:

            query = """
                INSERT INTO incidents (
                    device_id,
                    severity,
                    description,
                    impact_count
                )
                VALUES (%s, %s, %s, %s)
                RETURNING
                    incident_id,
                    device_id,
                    severity,
                    description,
                    status,
                    impact_count;
            """

            cursor.execute(
                query,
                (
                    device_id,
                    severity,
                    description,
                    impact_count
                )
            )

            incident_data = cursor.fetchone()
            connection.commit()

        # Convert the database result into an Incident object
        incident = Incident(*incident_data)

        return incident

    except Exception as error:
        print("Incident creation failed:", error)
        return None

    finally:
        connection.close()
