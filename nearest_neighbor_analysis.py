import random
import time
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np  # Import NumPy for linear fitting
from algorithms import *  # Assuming this imports nearest_neighbor and distance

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

def evaluate_performance():
    cities_sizes = range(5, 25001, 10)  # Reduce the sample size to 5, 10, 15
    nn_times = []
    nn_distances = []

    for size in cities_sizes:
        cities = generate_cities(size)
        G = create_graph(cities)

        # Nearest Neighbor Heuristic
        start_time = time.time()
        _, nn_distance = nearest_neighbor(cities)
        nn_elapsed_time = time.time() - start_time
        nn_distances.append(nn_distance)
        nn_times.append(nn_elapsed_time)

    # Plot the comparison graph for distances
    plt.figure(figsize=(12, 6))
    plt.plot(cities_sizes, nn_distances, label="Nearest Neighbor Heuristic", marker='o')

    # Fit a linear line to the distance data and plot it
    slope, intercept = np.polyfit(list(cities_sizes), nn_distances, 1)  # Linear fit (degree 1)
    plt.plot(cities_sizes, np.polyval([slope, intercept], list(cities_sizes)), label="Linear Fit", linestyle='--')

    plt.xlabel("Number of Cities")
    plt.ylabel("Total Distance")
    plt.title("Comparison of Nearest Neighbor Heuristic with Large Graphs")
    plt.legend()
    plt.grid(True)
    plt.show()

    # Plot the performance graph for time
    plt.figure(figsize=(12, 6))
    plt.plot(cities_sizes, nn_times, label="Nearest Neighbor Heuristic", marker='o')

    # Fit a linear line to the time data and plot it
    slope, intercept = np.polyfit(list(cities_sizes), nn_times, 1)  # Linear fit (degree 1)
    plt.plot(cities_sizes, np.polyval([slope, intercept], list(cities_sizes)), label="Linear Fit", linestyle='--')

    plt.xlabel("Number of Cities")
    plt.ylabel("Time (seconds)")
    plt.title("Performance Evaluation for Nearest Neighbor Heuristic with Large Graphs")
    plt.legend()
    plt.grid(True)
    plt.show()

# Example usage
evaluate_performance()
