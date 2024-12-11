import pytest
from algorithms import *
import networkx as nx

@pytest.fixture
def test_nearest_neighbor_3_cities():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(0, 1))  # Three cities at different positions
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0  # Ensure a valid tour distance is calculated


def test_nearest_neighbor_square():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(1, 1))
    G.add_node(3, pos=(0, 1))  # Four cities forming a square
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_collinear():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(2, 0))
    G.add_node(3, pos=(3, 0))  # Cities along a horizontal line
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_clusters():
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
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_single_city():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))  # Only one city at (0, 0)
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == 1
    assert total_distance == 0


def test_nearest_neighbor_no_cities():
    cities = []  # No cities
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == 0
    assert total_distance == 0


def test_nearest_neighbor_negative_coordinates():
    G = nx.Graph()
    G.add_node(0, pos=(-10, -10))
    G.add_node(1, pos=(-20, -20))
    G.add_node(2, pos=(-30, -30))
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_large_number_of_cities():
    G = nx.random_geometric_graph(100, radius=0.5, seed=42)
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_floating_points():
    G = nx.Graph()
    G.add_node(0, pos=(0.5, 0.5))
    G.add_node(1, pos=(1.5, 1.5))
    G.add_node(2, pos=(2.5, 2.5))
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_duplicate_cities():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(0, 0))
    G.add_node(2, pos=(1, 1))  # Two cities with the same coordinates
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_high_precision_floats():
    G = nx.Graph()
    G.add_node(0, pos=(0.12345, 0.12345))
    G.add_node(1, pos=(1.23456, 1.23456))
    G.add_node(2, pos=(2.34567, 2.34567))  # Floating-point precision
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_irregular_spacing():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(10, 0))
    G.add_node(2, pos=(0, 50))
    G.add_node(3, pos=(100, 100))  # Unevenly spaced cities
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_grid_layout():
    G = nx.Graph()
    for i in range(3):  # 3x3 grid
        for j in range(3):
            G.add_node(i * 3 + j, pos=(i, j))
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_cycle_completion():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(1, 1))
    G.add_node(3, pos=(0, 1))  # Square arrangement
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)  # Ensure the tour visits all cities
    assert total_distance >= 0


def test_nearest_neighbor_disjoint_sets():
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
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert total_distance >= 0


def test_nearest_neighbor_symmetry():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(2, 0))
    G.add_node(2, pos=(1, 1))
    G.add_node(3, pos=(1, -1))  # Non-symmetric layout
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert tour != tour[::-1]  # Ensure the tour is not symmetric
    assert total_distance >= 0


def test_nearest_neighbor_identical_distances():
    G = nx.Graph()
    G.add_node(0, pos=(0, 0))
    G.add_node(1, pos=(1, 0))
    G.add_node(2, pos=(0, 1))
    G.add_node(3, pos=(1, 1))  # All cities are at the same distance from (0,0)
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)  # Ensure unique cities in the tour
    assert total_distance >= 0


def test_nearest_neighbor_performance_large_input():
    G = nx.random_geometric_graph(1000, radius=0.5, seed=42)
    pos = nx.get_node_attributes(G, 'pos')
    cities = [pos[node] for node in sorted(G.nodes())]
    tour, total_distance = nearest_neighbor(cities)
    assert len(tour) == len(cities)
    assert len(set(tour)) == len(cities)
    assert total_distance >= 0
