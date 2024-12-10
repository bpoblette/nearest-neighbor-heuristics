import math
import random
import time
import matplotlib.pyplot as plt
import itertools
import networkx as nx

# Calculate the Euclidean distance between two cities
def distance(city1, city2):
    return math.sqrt((city2[0] - city1[0]) ** 2 + (city2[1] - city1[1]) ** 2)

# Nearest Neighbor Heuristic
def nearest_neighbor(cities):
    n = len(cities)
    visited = [False] * n
    tour = []
    total_distance = 0

    current_city = 0
    tour.append(current_city)
    visited[current_city] = True

    for _ in range(n - 1):
        nearest_city = None
        nearest_dist = float('inf')

        for i in range(n):
            if not visited[i]:
                dist = distance(cities[current_city], cities[i])
                if dist < nearest_dist:
                    nearest_dist = dist
                    nearest_city = i

        current_city = nearest_city
        tour.append(current_city)
        visited[current_city] = True
        total_distance += nearest_dist

    total_distance += distance(cities[current_city], cities[tour[0]])

    return tour, total_distance

# Brute force algorithm to solve TSP
#trying every perm possible to solve TSP
def brute_force(cities):
    n = len(cities)
    min_distance = float('inf')
    best_tour = None

    for perm in itertools.permutations(range(n)):
        total_distance = 0
        for i in range(n - 1):
            total_distance += distance(cities[perm[i]], cities[perm[i + 1]])
        total_distance += distance(cities[perm[-1]], cities[perm[0]])

        if total_distance < min_distance:
            min_distance = total_distance
            best_tour = perm

    return best_tour, min_distance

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
def evaluate_performance():
    cities_sizes = range(5, 11, 5)  # Reduce the sample size to 5, 10, 15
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
evaluate_performance()
