
class NetworkLink:

    def __init__(self, link_id, source_device_id, destination_device_id):
        self.link_id = link_id
        self.source_device_id = source_device_id
        self.destination_device_id = destination_device_id

    def __str__(self):
        return (
            f"Link ID: {self.link_id}, "
            f"Connection: {self.source_device_id} <-> "
            f"{self.destination_device_id}"
        )
