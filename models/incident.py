
class Incident:

    def __init__(
        self,
        incident_id,
        device_id,
        severity,
        description,
        status="OPEN",
        impact_count=0
    ):
        self.incident_id = incident_id
        self.device_id = device_id
        self.severity = severity
        self.description = description
        self.status = status
        self.impact_count = impact_count

    def resolve(self):
        self.status = "RESOLVED"

    def mark_in_progress(self):
        self.status = "IN_PROGRESS"

    def __str__(self):
        return (
            f"Incident ID: {self.incident_id}, "
            f"Device ID: {self.device_id}, "
            f"Severity: {self.severity}, "
            f"Status: {self.status}, "
            f"Impact: {self.impact_count}"
        )
