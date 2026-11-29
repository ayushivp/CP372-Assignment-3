# CP372-Assignment-3

# CP372 Assignment 3 – Routing Algorithms

## Project Description

This project implements a weighted computer network using Python. It demonstrates shortest-path routing using Dijkstra's algorithm, routing table generation, packet forwarding, network topology changes, and performance analysis.

## Features

- Creates a connected network containing 10 routers.
- Uses bidirectional weighted links between routers.
- Implements Dijkstra's shortest-path algorithm.
- Generates routing tables containing destination, next hop, and path cost.
- Simulates packet forwarding between routers.
- Simulates a link failure and recalculates routing tables.
- Tests performance using networks with 10, 20, 50, and 100 routers.
- Generates performance charts and a CSV results file.

## Requirements

- Python 3
- Matplotlib

## Installation

Install the required Python library:

```bash
python -m pip install matplotlib
```

## How to Run

### Run the Main Routing Simulation

```bash
python main.py
```

This runs the network topology, routing table generation, packet forwarding, and link failure simulation.

### Run Performance Analysis

```bash
python performance.py
```

This tests networks of different sizes and generates:

- `performance_results.csv`
- `average_path_length.png`
- `average_routing_cost.png`
- `computation_time.png`
- `failure_recalculation_time.png`

## Algorithms

The project uses Dijkstra's algorithm to calculate shortest paths based on link weights. Routing tables are updated after a simulated link failure so that packets can use an alternative route.

## Implementation Note

This project is a centralized simulation of shortest-path routing. It does not implement the distributed exchange or flooding of link-state advertisements used in real link-state routing protocols.

## Project Files

- `main.py` – Main network simulation and routing implementation.
- `performance.py` – Performance testing and chart generation.
- `performance_results.csv` – Performance measurement results.
- PNG chart files – Generated performance graphs.
