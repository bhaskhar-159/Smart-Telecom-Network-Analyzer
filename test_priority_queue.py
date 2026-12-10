
from models.incident import Incident
from algorithms.incident_priority import IncidentPriorityQueue


# Create the priority queue
priority_queue = IncidentPriorityQueue()


# Create sample incidents
incident1 = Incident(
    incident_id=101,
    device_id=2,
    severity="MEDIUM",
    description="Minor network connectivity issue",
    impact_count=2
)

incident2 = Incident(
    incident_id=102,
    device_id=3,
    severity="CRITICAL",
    description="Core network outage",
    impact_count=1
)

incident3 = Incident(
    incident_id=103,
    device_id=4,
    severity="HIGH",
    description="Multiple devices disconnected",
    impact_count=5
)

incident4 = Incident(
    incident_id=104,
    device_id=5,
    severity="HIGH",
    description="Regional network connectivity issue",
    impact_count=2
)

incident5 = Incident(
    incident_id=105,
    device_id=6,
    severity="LOW",
    description="Minor performance issue",
    impact_count=1
)


# Add incidents to the priority queue
priority_queue.add_incident(incident1)
priority_queue.add_incident(incident2)
priority_queue.add_incident(incident3)
priority_queue.add_incident(incident4)
priority_queue.add_incident(incident5)


print("\n========== INCIDENT PRIORITY QUEUE ==========")

print("Total incidents:", priority_queue.get_queue_size())

print("\nProcessing incidents in priority order:\n")


# Process incidents according to priority
while not priority_queue.is_empty():

    incident = priority_queue.get_next_incident()

    print(
        f"Incident ID: {incident.incident_id} | "
        f"Severity: {incident.severity} | "
        f"Impact: {incident.impact_count} | "
        f"Description: {incident.description}"
    )

print("\nAll incidents processed.")
print("=============================================")
