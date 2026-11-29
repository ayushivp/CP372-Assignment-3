
import random
import heapq
import time
import csv
import matplotlib.pyplot as plt


# Part A: Network Topology Design

class Router:
    def __init__(self, router_id):
        self.router_id = router_id
        self.neighbors = {}
        self.routing_table = {}

    def add_neighbor(self, router, cost):
        self.neighbors[router] = cost
    
    def receive_packet(self, packet, link_cost=0):
        if packet.path:
            packet.hop_count += 1

        packet.total_cost += link_cost
        packet.path.append(self.router_id)

        print(f"Router {self.router_id} received Packet.{packet.packet_id}")



# Part C: Packet Object

class Packet:
    def __init__(self, packet_id, source, destination):
        self.packet_id = packet_id
        self.source = source
        self.destination = destination
        self.path = []
        self.hop_count = 0
        self.total_cost = 0


class Network:
    def __init__(self):
        self.routers = {}

    def add_router(self, router_id):
        if router_id not in self.routers:
            self.routers[router_id] = Router(router_id)

    def add_link(self, router1, router2, cost):
        self.routers[router1].add_neighbor(router2, cost)
        self.routers[router2].add_neighbor(router1, cost)

    def display_topology(self):
        print("\n===== NETWORK TOPOLOGY =====")

        for router_id, router in self.routers.items():
            print(f"{router_id}: {router.neighbors}")


# Part B: Link-State Routing - Dijkstra's Algorithm

def dijkstra(network, source):
    distances = {router: float("inf") for router in network.routers}
    previous = {router: None for router in network.routers}

    distances[source] = 0
    priority_queue = [(0, source)]

    while priority_queue:
        current_cost, current_router = heapq.heappop(priority_queue)

        if current_cost > distances[current_router]:
            continue

        for neighbor, link_cost in network.routers[current_router].neighbors.items():
            new_cost = current_cost + link_cost

            if new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                previous[neighbor] = current_router
                heapq.heappush(priority_queue, (new_cost, neighbor))

    return distances, previous


def generate_routing_tables(network):
    # Clear old entries before recalculating
    for router in network.routers.values():
        router.routing_table.clear()
        
    for router in network.routers.values():
        router.routing_table.clear()

    for source in network.routers:
        distances, previous = dijkstra(network, source)

        for destination in network.routers:
            if destination == source or distances[destination] == float("inf"):
                continue

            current = destination

            while previous[current] != source:
                current = previous[current]

                if current is None:
                    break

            if current is not None:
                network.routers[source].routing_table[destination] = {
                    "next_hop": current,
                    "cost": distances[destination]
                }


def display_routing_table(network, router_id):
    router = network.routers[router_id]

    print(f"\n===== ROUTING TABLE: {router_id} =====")
    print(f"{'Destination':<15}{'Next Hop':<15}{'Cost':<10}")

    for destination, info in sorted(router.routing_table.items()):
        print(
            f"{destination:<15}"
            f"{info['next_hop']:<15}"
            f"{info['cost']:<10}"
        )


def display_all_routing_tables(network):
    for router_id in network.routers:
        display_routing_table(network, router_id)

# Simulate packet forwarding through routers

def forward_packet(network, packet):
    current_router = packet.source

    print(f"\n<Input>: Packet.{packet.packet_id}; "
          f"Source: {packet.source}; "
          f"Destination: {packet.destination}")

    # Source router receives the packet
    network.routers[current_router].receive_packet(packet)

    while current_router != packet.destination:

        router = network.routers[current_router]

        if packet.destination not in router.routing_table:
            print("Destination is unreachable!")
            return

        next_hop = router.routing_table[packet.destination]["next_hop"]

        link_cost = router.neighbors[next_hop]

        # Pass packet to the next router object
        network.routers[next_hop].receive_packet(packet, link_cost)

        current_router = next_hop

    print("\n===== PACKET DELIVERY SUCCESSFUL =====")
    print(f"Forwarding Path for Packet.{packet.packet_id}: "
          + " -> ".join(packet.path))
    print(f"Hop Count: {packet.hop_count}")
    print(f"Total Cost: {packet.total_cost}")



def create_network():
    network = Network()

    # Create 10 routers
    for i in range(1, 11):
        network.add_router(f"R{i}")

    # Connect routers with bidirectional links and costs
    links = [
        ("R1", "R2", 4),
        ("R1", "R3", 2),
        ("R2", "R3", 1),
        ("R2", "R4", 5),
        ("R3", "R4", 8),
        ("R3", "R5", 10),
        ("R4", "R5", 2),
        ("R4", "R6", 6),
        ("R5", "R6", 3),
        ("R5", "R7", 7),
        ("R6", "R8", 4),
        ("R7", "R8", 2),
        ("R7", "R9", 5),
        ("R8", "R9", 3),
        ("R9", "R10", 4),
        ("R8", "R10", 8)
    ]

    for router1, router2, cost in links:
        network.add_link(router1, router2, cost)

    return network

def get_route_info(network, source, destination):
    distances, previous = dijkstra(network, source)

    if distances[destination] == float("inf"):
        return None, float("inf")

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path, distances[destination]


def simulate_topology_change(network, source, destination):
    print("\n========== PART D: TOPOLOGY CHANGE ==========")

    # Get the original route
    old_path, old_cost = get_route_info(network, source, destination)

    print("\nOriginal Route:")
    print(" -> ".join(old_path))
    print(f"Original Cost: {old_cost}")

    # Simulate a random delay
    delay = random.uniform(1, 3)
    print(f"\nA link failure will occur in {delay:.2f} seconds...")
    time.sleep(delay)

    # Select a random link from the original shortest route
    possible_links = []

    for i in range(len(old_path) - 1):
        possible_links.append((old_path[i], old_path[i + 1]))

    failed_link = random.choice(possible_links)
    router1, router2 = failed_link

    # Remove the link in both directions
    del network.routers[router1].neighbors[router2]
    del network.routers[router2].neighbors[router1]

    print(f"\nLINK FAILURE: {router1} <-> {router2}")

    # Recalculate all routing tables
    print("\nRecalculating routing tables...")
    generate_routing_tables(network)

    print("\nUPDATED ROUTING TABLES:")
    display_all_routing_tables(network)

    # Get the new route
    new_path, new_cost = get_route_info(network, source, destination)

    print("\n========== ROUTE COMPARISON ==========")
    print("Original Route: " + " -> ".join(old_path))
    print(f"Original Cost: {old_cost}")

    print("\nUpdated Route: " + " -> ".join(new_path))
    print(f"Updated Cost: {new_cost}")

    if new_cost > old_cost:
        print("\nThe new route has a higher cost due to the link failure.")
    elif new_cost == old_cost:
        print("\nThe new route has the same total cost.")
    else:
        print("\nThe new route has a lower total cost.")

    # Test packet forwarding using the updated routing tables
    print("\nTesting packet forwarding after the failure...")
    packet = Packet(2, source, destination)
    forward_packet(network, packet)


if __name__ == "__main__":
    network = create_network()

    network.display_topology()

    generate_routing_tables(network)

    display_all_routing_tables(network)

    # Part C: Packet Forwarding
    packet = Packet(1, "R1", "R10")
    forward_packet(network, packet)

    # Part D: Topology Change
    simulate_topology_change(network, "R1", "R10")

