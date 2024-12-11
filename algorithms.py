import itertools
import math

# Calculate the Euclidean distance between two cities
def distance(city1, city2):
    return math.sqrt((city2[0] - city1[0]) ** 2 + (city2[1] - city1[1]) ** 2)

# Nearest Neighbor Heuristic
def nearest_neighbor(cities):
    n = len(cities)
    visited = [False] * n
    tour = []
    total_distance = 0
    
    #handles edge case where there is no city
    if (cities == [] or len(cities) == 0):
        return tour, total_distance
    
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
    if n == 0:
        return [], 0  # Return an empty tour and a distance of 0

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

    return list(best_tour), min_distance
