
from services.network_service import load_network
from services.incident_service import create_incident
from algorithms.bfs import analyze_network_impact


def main():

    # STEP 1: Load network data from PostgreSQL
    devices, links, graph = load_network()

    if devices is None or graph is None:
        print("Unable to load network.")
        return

    # STEP 2: Create device ID-to-name mapping
    device_names = {
        device.device_id: device.device_name
        for device in devices
    }

    # STEP 3: Find the core router
    core_device = next(
        (
            device for device in devices
            if device.device_name == "CORE-R1"
        ),
        None
    )

    # STEP 4: Select the device to simulate as failed
    failed_device = next(
        (
            device for device in devices
            if device.device_name == "SW-01"
        ),
        None
    )

    if core_device is None or failed_device is None:
        print("Required devices were not found.")
        return

    print("\n========== NETWORK FAILURE SIMULATION ==========")

    print("Monitoring Device:", core_device.device_name)
    print("Failed Device:", failed_device.device_name)

    # STEP 5: Perform BFS impact analysis
    result = analyze_network_impact(
        graph,
        core_device.device_id,
        failed_device.device_id
    )

    print("\nAffected Devices:")

    for device_id in sorted(result["affected_devices"]):
        print("-", device_names[device_id])

    impact_count = result["impact_count"]

    print("\nTotal Impact:", impact_count)

    # STEP 6: Create an incident in PostgreSQL
    incident = create_incident(
        device_id=failed_device.device_id,
        severity="CRITICAL",
        description=(
            f"Simulated failure detected on "
            f"{failed_device.device_name}"
        ),
        impact_count=impact_count
    )

    if incident is None:
        print("\nIncident could not be created.")
        return

    # STEP 7: Display saved incident details
    print("\n========== INCIDENT CREATED ==========")

    print("Incident ID:", incident.incident_id)
    print("Device:", device_names[incident.device_id])
    print("Severity:", incident.severity)
    print("Description:", incident.description)
    print("Status:", incident.status)
    print("Impact Count:", incident.impact_count)

    print("\nIncident successfully saved to PostgreSQL.")
    print("=======================================")


if __name__ == "__main__":
    main()
