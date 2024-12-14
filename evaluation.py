import random
import time
import matplotlib.pyplot as plt
import networkx as nx
from algorithms import *

# Generate random cities
def generate_cities(num_cities):
    return [(random.uniform(0, 50), random.uniform(0, 50)) for _ in range(num_cities)]

# Create graph using networkx
def create_graph(cities):
    G = nx.Graph()
    for i, city in enumerate(cities):
        G.add_node(i, pos=city)
    
    for i in range(len(cities)):
        for j in range(i + 1, len(cities)):
            dist = distance(cities[i], cities[j])
            G.add_edge(i, j, weight=dist)
    
    return G

# Performance evaluation and comparison with a smaller sample size
def evaluate_performance(graph_size):
    cities_sizes = range(5, graph_size, 1)  
    nn_times = []
    bf_times = []
    nn_distances = []
    bf_distances = []

    for size in cities_sizes:
        cities = generate_cities(size)
        G = create_graph(cities)

        # Nearest Neighbor Heuristic
        start_time = time.time()
        _, nn_distance = nearest_neighbor(cities)
        nn_elapsed_time = time.time() - start_time
        nn_distances.append(nn_distance)
        nn_times.append(nn_elapsed_time)

        # Brute Force Algorithm
        start_time = time.time()
        _, bf_distance = brute_force(cities)
        bf_elapsed_time = time.time() - start_time
        bf_distances.append(bf_distance)
        bf_times.append(bf_elapsed_time)

    # Plot the comparison graph for distances
    plt.figure(figsize=(12, 6))
    plt.plot(cities_sizes, nn_distances, label="Nearest Neighbor Heuristic", marker='o')
    plt.plot(cities_sizes, bf_distances, label="Brute Force Algorithm", marker='x')
    plt.xlabel("Number of Cities")
    plt.ylabel("Total Distance")
    plt.title("Comparison of Nearest Neighbor Heuristic vs Brute Force for TSP")
    plt.legend()
    plt.grid(True)
    plt.show()

    # Plot the performance graph for time
    plt.figure(figsize=(12, 6))
    plt.plot(cities_sizes, nn_times, label="Nearest Neighbor Heuristic", marker='o')
    plt.plot(cities_sizes, bf_times, label="Brute Force Algorithm", marker='x')
    plt.xlabel("Number of Cities")
    plt.ylabel("Time (seconds)")
    plt.title("Performance Evaluation for Nearest Neighbor Heuristic vs Brute Force")
    plt.legend()
    plt.grid(True)
    plt.show()

# Example usage
# Note: 10 seems like the ideal input for max graph size. 
# After this it begins to take too long to compute.
# This is because permutations is O(n!) and nearest neighbor is O(n^2)
max_graph_size = int(input("Enter a max graph size for testing: "))
evaluate_performance(max_graph_size)
