
class Device:

    def __init__(self, device_id, device_name, device_type, location, status="UP"):
        self.device_id = device_id
        self.device_name = device_name
        self.device_type = device_type
        self.location = location
        self.status = status

    def mark_down(self):
        self.status = "DOWN"

    def mark_up(self):
        self.status = "UP"

    def __str__(self):
        return (
            f"Device ID: {self.device_id}, "
            f"Name: {self.device_name}, "
            f"Type: {self.device_type}, "
            f"Location: {self.location}, "
            f"Status: {self.status}"
        )
