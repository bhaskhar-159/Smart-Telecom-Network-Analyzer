
class NetworkGraph:

    def __init__(self):
        # Stores each device and its connected devices
        self.adjacency_list = {}

    def add_device(self, device_id):
        # Add a device only if it is not already present
        if device_id not in self.adjacency_list:
            self.adjacency_list[device_id] = []

    def add_connection(self, source_id, destination_id):
        # Make sure both devices exist in the graph
        self.add_device(source_id)
        self.add_device(destination_id)

        # Add a connection in both directions
        if destination_id not in self.adjacency_list[source_id]:
            self.adjacency_list[source_id].append(destination_id)

        if source_id not in self.adjacency_list[destination_id]:
            self.adjacency_list[destination_id].append(source_id)

    def display_graph(self, device_names):

        print("\nNETWORK TOPOLOGY")
        print("----------------")

        for device_id, neighbors in self.adjacency_list.items():

            device_name = device_names.get(
                device_id, str(device_id)
            )

            neighbor_names = [
                device_names.get(neighbor_id, str(neighbor_id))
                for neighbor_id in neighbors
            ]

            print(f"{device_name} -> {', '.join(neighbor_names)}")
