import pytest
from src.scenarios import (create_city_network, create_stadium_network, apply_rush_hour, apply_game_day)
from src.simulation import TrafficSimulation
def test_city_network():
    network = create_city_network()
    assert len(network.get_intersections()) == 9
    assert len(network.get_roads()) == 14

def test_stadium_network():
    network = create_stadium_network()
    assert len(network.get_intersections()) == 8
    assert len(network.get_roads()) == 10

def test_find_city_route():
    simulation = TrafficSimulation(create_city_network())
    result = simulation.find_route("Home", "Office")
    assert result["reachable"] is True
    assert result["path"][0] == "Home"
    assert result["path"][-1] == "Office"
    assert result["travel_time"] > 0
    assert result["distance"] > 0
def test_find_stadium_route():
    simulation = TrafficSimulation(create_stadium_network())
    result = simulation.find_route("Highway", "Stadium")
    assert result["reachable"] is True
    assert result["path"] == ["Highway", "West Entry", "Parking A", "Stadium"]
    assert result["travel_time"] == pytest.approx(10)
    assert result["distance"] == pytest.approx(6)
def test_rush_hour():
    network = create_city_network()
    apply_rush_hour(network)
    road = network.get_road("Downtown", "Office")
    assert road["congestion"] == 3
    assert road["travel_time"] == pytest.approx(road["base_travel_time"] * 3)
def test_game_day_rerouting():
    network = create_stadium_network()
    simulation = TrafficSimulation(network)
    original = simulation.find_route("Highway", "Stadium")
    apply_game_day(network)
    result = simulation.compare_routes(original, "Highway", "Stadium")

    assert result["route_changed"] is True
    assert result["updated_route"]["path"] == [
        "Highway", "East Entry", "Parking B", "Stadium"
    ]
    assert result["time_saved"] > 0
def test_no_traffic_changes():
    simulation = TrafficSimulation(create_city_network())
    original = simulation.find_route("Home", "Office")
    result = simulation.compare_routes(original, "Home", "Office")
    assert result["route_changed"] is False
    assert result["time_saved"] == pytest.approx(0)
def test_closed_original_route():
    simulation = TrafficSimulation(create_stadium_network())
    original = simulation.find_route("Highway", "Stadium")
    simulation.traffic.close_road("Highway", "West Entry")
    result = simulation.compare_routes(original, "Highway", "Stadium")
    assert result["route_changed"] is True
    assert result["updated_route"]["reachable"] is True
    assert result["original_current_time"] == float("inf")
    assert result["time_saved"] is None
def test_unreachable_destination():
    simulation = TrafficSimulation(create_stadium_network())
    simulation.traffic.close_road("Highway", "West Entry")
    simulation.traffic.close_road("Highway", "East Entry")
    result = simulation.find_route("Highway", "Stadium")
    assert result["reachable"] is False
    assert result["path"] == []
    assert result["travel_time"] == float("inf")
def test_same_location():
    simulation = TrafficSimulation(create_city_network())
    result = simulation.find_route("Home", "Home")
    assert result["reachable"] is True
    assert result["travel_time"] == 0
    assert result["distance"] == 0