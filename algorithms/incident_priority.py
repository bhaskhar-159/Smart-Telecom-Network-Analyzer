
import heapq


class IncidentPriorityQueue:

    # Lower number means higher priority
    SEVERITY_RANK = {
        "CRITICAL": 1,
        "HIGH": 2,
        "MEDIUM": 3,
        "LOW": 4
    }

    def __init__(self):
        self.heap = []

    def add_incident(self, incident):

        severity_rank = self.SEVERITY_RANK.get(
            incident.severity.upper()
        )

        if severity_rank is None:
            raise ValueError(
                f"Invalid incident severity: {incident.severity}"
            )

        # Priority order:
        # 1. Lower severity rank first
        # 2. Higher impact count first
        # 3. Lower incident ID first
        priority = (
            severity_rank,
            -incident.impact_count,
            incident.incident_id,
            incident
        )

        heapq.heappush(self.heap, priority)

    def get_next_incident(self):

        if not self.heap:
            return None

        priority = heapq.heappop(self.heap)

        return priority[3]

    def is_empty(self):
        return len(self.heap) == 0

    def get_queue_size(self):
        return len(self.heap)
