
from services.network_service import load_network


def main():

    print("SMART TELECOM NETWORK ANALYZER")
    print("================================")

    devices, links, graph = load_network()

    if devices is None:
        print("Unable to load network. Check the database connection.")
        return

    print("\nDEVICES")
    print("-------")

    for device in devices:
        print(device)

    print("\nTOTAL DEVICES:", len(devices))
    print("TOTAL LINKS:", len(links))

    # Create a mapping of device IDs to device names
    device_names = {
        device.device_id: device.device_name
        for device in devices
    }

    # Display the network topology
    graph.display_graph(device_names)


if __name__ == "__main__":
    main()
