
from database.connection import get_connection

from models.device import Device
from models.network_link import NetworkLink

from algorithms.graph import NetworkGraph


def load_network():

    connection = get_connection()

    if connection is None:
        return None, None, None

    try:
        with connection.cursor() as cursor:

            # Fetch all network devices
            cursor.execute("""
                SELECT
                    device_id,
                    device_name,
                    device_type,
                    location,
                    status
                FROM devices
                ORDER BY device_id;
            """)

            device_rows = cursor.fetchall()

            # Fetch all network connections
            cursor.execute("""
                SELECT
                    link_id,
                    source_device_id,
                    destination_device_id
                FROM network_links
                ORDER BY link_id;
            """)

            link_rows = cursor.fetchall()

        # Convert database rows into Python objects
        devices = [
            Device(*row) for row in device_rows
        ]

        links = [
            NetworkLink(*row) for row in link_rows
        ]

        # Create the graph
        graph = NetworkGraph()

        # Add every device, including devices without connections
        for device in devices:
            graph.add_device(device.device_id)

        # Add connections to the graph
        for link in links:
            graph.add_connection(
                link.source_device_id,
                link.destination_device_id
            )

        return devices, links, graph

    except Exception as error:
        print("Error loading network data:", error)
        return None, None, None

    finally:
        connection.close()
