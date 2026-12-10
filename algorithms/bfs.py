
from collections import deque


def find_reachable_devices(graph, start_device_id, down_devices=None):
    """
    Find all devices reachable from the starting device
    using Breadth-First Search (BFS).
    """

    if down_devices is None:
        down_devices = set()

    # If the starting device is down, nothing is reachable.
    if start_device_id in down_devices:
        return set()

    visited = set()
    queue = deque([start_device_id])

    visited.add(start_device_id)

    while queue:

        current_device = queue.popleft()

        # Get devices directly connected to the current device
        neighbors = graph.adjacency_list.get(current_device, [])

        for neighbor in neighbors:

            # Skip devices that are down
            if neighbor in down_devices:
                continue

            # Visit only devices that have not been visited
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visited


def analyze_network_impact(graph, start_device_id, failed_device_id):

    # Step 1: Find reachable devices before the failure
    reachable_before = find_reachable_devices(
        graph,
        start_device_id
    )

    # Step 2: Simulate the failed device
    down_devices = {failed_device_id}

    # Step 3: Find reachable devices after the failure
    reachable_after = find_reachable_devices(
        graph,
        start_device_id,
        down_devices
    )

    # Step 4: Identify devices that lost connectivity
    affected_devices = (
        reachable_before - reachable_after - down_devices
    )

    return {
        "reachable_before": reachable_before,
        "reachable_after": reachable_after,
        "failed_device": failed_device_id,
        "affected_devices": affected_devices,
        "impact_count": len(affected_devices)
    }
