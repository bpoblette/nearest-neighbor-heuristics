import pytest
from algorithms import *
import networkx as nx
from itertools import permutations

@pytest.fixture
def test_brute_force_3_cities():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(0, 1))  # Three cities at different positions
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_square():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(1, 1))
    G.add_node(3, pos=(0, 1))  # Four cities forming a square
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_collinear():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(2, 0))
    G.add_node(3, pos=(3, 0))  # Cities along a horizontal line
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_clusters():
    G = nx.Graph()
    # Cluster 1
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(0, 1))
    # Cluster 2
    G.add_node(3, pos=(10, 10))
    G.add_node(4, pos=(11, 10))
    G.add_node(5, pos=(10, 11))
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_single_city():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))  # Only one city at (0, 0)
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == 1
    assert total_distance == 0


def test_brute_force_no_cities():
    cities = []  # No cities
    tour, total_distance = brute_force(cities)
    assert len(tour) == 0
    assert total_distance == 0


def test_brute_force_negative_coordinates():
    G = nx.Graph()
    G.add_node(0, pos=(-10, -10))
    G.add_node(1, pos=(-20, -20))
    G.add_node(2, pos=(-30, -30))
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_large_number_of_cities():
    G = nx.random_geometric_graph(10, radius=0.5, seed=42)  # Reduced for performance
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_floating_points():
    G = nx.Graph()
    G.add_node(0, pos=(0.5, 0.5))
    G.add_node(1, pos=(1.5, 1.5))
    G.add_node(2, pos=(2.5, 2.5))
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_duplicate_cities():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(0, 0))
    G.add_node(2, pos=(1, 1))  # Two cities with the same coordinates
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_high_precision_floats():
    G = nx.Graph()
    G.add_node(0, pos=(0.12345, 0.12345))
    G.add_node(1, pos=(1.23456, 1.23456))
    G.add_node(2, pos=(2.34567, 2.34567))  # Floating-point precision
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_irregular_spacing():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(10, 0))
    G.add_node(2, pos=(0, 50))
    G.add_node(3, pos=(100, 100))  # Unevenly spaced cities
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_grid_layout():
    G = nx.Graph()
    for i in range(3):  # 3x3 grid
        for j in range(3):
            G.add_node(i * 3 + j, pos=(i, j))
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_cycle_completion():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(1, 1))
    G.add_node(3, pos=(0, 1))  # Square arrangement
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)  # Ensure the tour visits all cities


def test_brute_force_disjoint_sets():
    G = nx.Graph()
    # Cluster 1
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(0, 1))
    # Cluster 2 (disjoint)
    G.add_node(3, pos=(10, 10))
    G.add_node(4, pos=(11, 10))
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)


def test_brute_force_symmetry():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(2, 0))
    G.add_node(2, pos=(1, 1))
    G.add_node(3, pos=(1, -1))  # Non-symmetric layout
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert tour != tour[::-1]  # Ensure the tour is not symmetric


def test_brute_force_identical_distances():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(0, 1))
    G.add_node(3, pos=(1, 1))  # All cities are at the same distance from (0,0)
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)  # Ensure unique cities in the tour


def test_brute_force_performance_large_input():
    G = nx.random_geometric_graph(10, radius=0.5, seed=42)  # Reduced for performance
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = brute_force(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
