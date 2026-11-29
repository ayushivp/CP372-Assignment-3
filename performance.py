
import random
import time
import csv
import matplotlib.pyplot as plt

from main import Network, generate_routing_tables, dijkstra


def create_random_network(size):
    network = Network()

    for i in range(1, size + 1):
        network.add_router(f"R{i}")

    # Create a ring so every router is connected
    for i in range(1, size):
        network.add_link(f"R{i}", f"R{i + 1}", random.randint(1, 10))

    network.add_link(f"R{size}", "R1", random.randint(1, 10))

    # Add extra random links to create alternative paths
    extra_links = size * 2

    for _ in range(extra_links):
        router1 = f"R{random.randint(1, size)}"
        router2 = f"R{random.randint(1, size)}"

        if router1 != router2:
            if router2 not in network.routers[router1].neighbors:
                network.add_link(router1, router2, random.randint(1, 10))

    return network


def measure_network(network):
    start_time = time.perf_counter()

    generate_routing_tables(network)

    computation_time = time.perf_counter() - start_time

    total_hops = 0
    total_cost = 0
    total_paths = 0

    # Measure shortest paths between every pair of routers
    for source in network.routers:
        distances, previous = dijkstra(network, source)

        for destination in network.routers:
            if source == destination:
                continue

            if distances[destination] == float("inf"):
                continue

            # Count the number of links in the shortest path
            current = destination
            hops = 0

            while current != source:
                current = previous[current]

                if current is None:
                    break

                hops += 1

            if current == source:
                total_hops += hops
                total_cost += distances[destination]
                total_paths += 1

    average_path_length = total_hops / total_paths if total_paths else 0
    average_routing_cost = total_cost / total_paths if total_paths else 0

    routing_entries = sum(
        len(router.routing_table)
        for router in network.routers.values()
    )

    return {
        "routers": len(network.routers),
        "average_path_length": average_path_length,
        "average_routing_cost": average_routing_cost,
        "routing_entries": routing_entries,
        "computation_time": computation_time
    }


def simulate_link_failure(network):
    # Collect each undirected link only once
    links = []

    for router_id, router in network.routers.items():
        for neighbor in router.neighbors:
            if router_id < neighbor:
                links.append((router_id, neighbor))

    # Randomly select and remove one link
    failed_link = random.choice(links)

    router1, router2 = failed_link

    del network.routers[router1].neighbors[router2]
    del network.routers[router2].neighbors[router1]

    return failed_link


def run_performance_tests():
    random.seed(42)

    network_sizes = [10, 20, 50, 100]
    results = []

    print("\n===== PART E: PERFORMANCE ANALYSIS =====")

    for size in network_sizes:
        print(f"\nTesting network with {size} routers...")

        network = create_random_network(size)

        # Measure normal network performance
        result = measure_network(network)
        results.append(result)

        print(f"Average Path Length: {result['average_path_length']:.2f}")
        print(f"Average Routing Cost: {result['average_routing_cost']:.2f}")
        print(f"Routing Table Entries: {result['routing_entries']}")
        print(f"Computation Time: {result['computation_time']:.6f} seconds")

        # Simulate a link failure and measure recomputation
        failed_link = simulate_link_failure(network)

        start_time = time.perf_counter()
        generate_routing_tables(network)
        updated_time = time.perf_counter() - start_time

        result["recalculation_time"] = updated_time

        print(f"Failed Link: {failed_link[0]} - {failed_link[1]}")
        print(f"Recalculation Time After Failure: {updated_time:.6f} seconds")

    # Save results to CSV
    with open("performance_results.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    # Get values for charts
    sizes = [r["routers"] for r in results]

    # Chart 1: Average path length
    path_lengths = [r["average_path_length"] for r in results]

    plt.figure()
    plt.plot(sizes, path_lengths, marker="o")
    plt.title("Average Path Length by Network Size")
    plt.xlabel("Number of Routers")
    plt.ylabel("Average Path Length (Hops)")
    plt.grid(True)
    plt.savefig("average_path_length.png")
    plt.close()

    # Chart 2: Average routing cost
    costs = [r["average_routing_cost"] for r in results]

    plt.figure()
    plt.plot(sizes, costs, marker="o")
    plt.title("Average Routing Cost by Network Size")
    plt.xlabel("Number of Routers")
    plt.ylabel("Average Routing Cost")
    plt.grid(True)
    plt.savefig("average_routing_cost.png")
    plt.close()

    # Chart 3: Routing computation time
    times = [r["computation_time"] for r in results]

    plt.figure()
    plt.plot(sizes, times, marker="o")
    plt.title("Routing Computation Time by Network Size")
    plt.xlabel("Number of Routers")
    plt.ylabel("Computation Time (seconds)")
    plt.grid(True)
    plt.savefig("computation_time.png")
    plt.close()

    # Chart 4: Recalculation time after link failure
    recalculation_times = [r["recalculation_time"] for r in results]

    plt.figure()
    plt.plot(sizes, recalculation_times, marker="o")
    plt.title("Recalculation Time After Link Failure")
    plt.xlabel("Number of Routers")
    plt.ylabel("Recalculation Time (seconds)")
    plt.grid(True)
    plt.savefig("failure_recalculation_time.png")
    plt.close()

    # Completion messages
    print("\n===== PERFORMANCE TESTING COMPLETE =====")
    print("Saved: performance_results.csv")
    print("Saved: average_path_length.png")
    print("Saved: average_routing_cost.png")
    print("Saved: computation_time.png")
    print("Saved: failure_recalculation_time.png")


if __name__ == "__main__":
    run_performance_tests()
