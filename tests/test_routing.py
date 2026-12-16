import pytest
from src.road_network import RoadNetwork
from src.routing import dijkstra
@pytest.fixture
def network():
    road_network = RoadNetwork()
    road_network.add_intersection("A", 0, 0)
    road_network.add_intersection("B", 1, 1)
    road_network.add_intersection("C", 1, -1)
    road_network.add_intersection("D", 2, 0)
    road_network.add_road("A", "B", 4, 60)
    road_network.add_road("B", "D", 3, 60)
    road_network.add_road("A", "C", 2, 60)
    road_network.add_road("C", "D", 8, 60)
    return road_network

def test_shortest_route(network):
    path, travel_time = dijkstra(network, "A", "D")
    assert path == ["A", "B", "D"]
    assert travel_time == pytest.approx(7)
def test_alternative_route(network):
    network.get_road("B", "D")["closed"] = True
    path, travel_time = dijkstra(network, "A", "D")
    assert path == ["A", "C", "D"]
    assert travel_time == pytest.approx(10)

def test_unreachable_destination(network):
    network.get_road("B", "D")["closed"] = True
    network.get_road("C", "D")["closed"] = True
    path, travel_time = dijkstra(network, "A", "D")
    assert path == []
    assert travel_time == float("inf")

def test_same_start_and_destination(network):
    path, travel_time = dijkstra(network, "A", "A")

    assert path == ["A"]
    assert travel_time == 0
def test_invalid_start(network):
    with pytest.raises(ValueError):
        dijkstra(network, "X", "D")

def test_invalid_destination(network):
    with pytest.raises(ValueError):
        dijkstra(network, "A", "X")

def test_congested_road(network):
    network.get_road("B", "D")["travel_time"] = 20
    path, travel_time = dijkstra(network, "A", "D")
    assert path == ["A", "C", "D"]
    assert travel_time == pytest.approx(10)
def test_reverse_route(network):
    path, travel_time = dijkstra(network, "D", "A")
    assert path == ["D", "B", "A"]
    assert travel_time == pytest.approx(7)

def test_invalid_road_distance(network):
    with pytest.raises(ValueError):
        network.add_road("A", "D", -5, 60)
def test_invalid_speed_limit(network):
    with pytest.raises(ValueError):
        network.add_road("A", "D", 5, 0)
