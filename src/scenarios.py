from src.road_network import RoadNetwork
from src.traffic import TrafficManager
def create_city_network():
    """Create a road network for everyday city travel."""
    network = RoadNetwork()
    intersections = [
        ("Home", 0, 2),
        ("University", 2, 2),
        ("Hospital", 4, 2),
        ("West End", 0, 1),
        ("Downtown", 2, 1),
        ("Office", 4, 1),
        ("Park", 0, 0),
        ("Shopping Mall", 2, 0),
        ("Train Station", 4, 0)
    ]
    for name, x, y in intersections:
        network.add_intersection(name, x, y)
    # Road distance in km and speed limit in km/h
    roads = [
        ("Home", "University", 3, 40),
        ("University", "Hospital", 4, 50),
        ("Home", "West End", 2, 40),
        ("University", "Downtown", 2, 30),
        ("Hospital", "Office", 2, 40),
        ("West End", "Downtown", 3, 40),
        ("Downtown", "Office", 3, 40),
        ("West End", "Park", 2, 30),
        ("Downtown", "Shopping Mall", 2, 30),
        ("Office", "Train Station", 2, 40),
        ("Park", "Shopping Mall", 3, 40),
        ("Shopping Mall", "Train Station", 3, 40),
        ("University", "West End", 4, 50),
        ("Downtown", "Train Station", 4, 50)
    ]
    for start, end, distance, speed in roads:
        network.add_road(start, end, distance, speed)
    return network
def create_stadium_network():
    """Create a road network around a sports venue."""
    network = RoadNetwork()
    intersections = [
        ("Highway", 2, 4),
        ("West Entry", 0, 3),
        ("East Entry", 4, 3),
        ("Parking A", 0, 1),
        ("Parking B", 4, 1),
        ("Stadium", 2, 1),
        ("Transit Station", 0, 0),
        ("Exit Road", 4, 0)
    ]
    for name, x, y in intersections:
        network.add_intersection(name, x, y)
    roads = [
        ("Highway", "West Entry", 3, 60),
        ("Highway", "East Entry", 4, 60),
        ("West Entry", "Parking A", 2, 30),
        ("East Entry", "Parking B", 2, 30),
        ("Parking A", "Parking B", 3, 30),
        ("Parking A", "Stadium", 1, 20),
        ("Parking B", "Stadium", 1, 20),
        ("Stadium", "Transit Station", 2, 30),
        ("Stadium", "Exit Road", 2, 30),
        ("Transit Station", "Exit Road", 4, 40)
    ]
    for start, end, distance, speed in roads:
        network.add_road(start, end, distance, speed)
    return network
def apply_rush_hour(network):
    """Simulate heavy traffic during a city commute."""

    traffic = TrafficManager(network)

    traffic.set_congestion("University", "Downtown", 2.5)
    traffic.set_congestion("West End", "Downtown", 2)
    traffic.set_congestion("Downtown", "Office", 3)
    traffic.set_congestion("Downtown", "Shopping Mall", 2)
def apply_game_day(network):
    """Simulate increased traffic around a stadium."""
    traffic = TrafficManager(network)
    traffic.set_congestion("Highway", "West Entry", 2)
    traffic.set_congestion("West Entry", "Parking A", 3)
    traffic.set_congestion("Parking A", "Stadium", 3.5)
    traffic.set_congestion("East Entry", "Parking B", 1.5)
    traffic.set_congestion("Parking B", "Stadium", 2)
