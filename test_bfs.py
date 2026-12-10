
from services.network_service import load_network
from algorithms.bfs import analyze_network_impact


# Load devices and graph from PostgreSQL
devices, links, graph = load_network()

if devices is not None and graph is not None:

    # Create a device ID-to-name mapping
    device_names = {
        device.device_id: device.device_name
        for device in devices
    }

    # Find the core router ID
    core_device = next(
        device for device in devices
        if device.device_name == "CORE-R1"
    )

    # Find the switch we want to simulate as failed
    failed_device = next(
        device for device in devices
        if device.device_name == "SW-01"
    )

    # Analyze network impact
    result = analyze_network_impact(
        graph,
        core_device.device_id,
        failed_device.device_id
    )

    print("\n========== NETWORK IMPACT ANALYSIS ==========")

    print("\nFailed Device:")
    print(device_names[result["failed_device"]])

    print("\nReachable Devices Before Failure:")
    for device_id in sorted(result["reachable_before"]):
        print("-", device_names[device_id])

    print("\nReachable Devices After Failure:")
    for device_id in sorted(result["reachable_after"]):
        print("-", device_names[device_id])

    print("\nAffected Devices:")
    for device_id in sorted(result["affected_devices"]):
        print("-", device_names[device_id])

    print("\nTotal Affected Devices:")
    print(result["impact_count"])

    print("\n==============================================")
