from src.routing import dijkstra
from src.traffic import TrafficManager
class TrafficSimulation:
    """Compares routes under changing traffic conditions."""
    def __init__(self, road_network):
        self.road_network = road_network
        self.traffic = TrafficManager(road_network)
    def find_route(self, start, destination):
        path, travel_time = dijkstra(self.road_network, start, destination)
        return {
            "path": path,
            "travel_time": travel_time,
            "distance": self.calculate_distance(path),
            "reachable": bool(path)
        }
    def calculate_distance(self, path):
        total_distance = 0
        for index in range(len(path) - 1):
            start = path[index]
            end = path[index + 1]
            road = self.road_network.get_road(start, end)
            total_distance += road["distance"]
        return total_distance
    def calculate_route_time(self, path):
        if not path:
            return float("inf")
        total_time = 0
        for index in range(len(path) - 1):
            start = path[index]
            end = path[index + 1]
            road = self.road_network.get_road(start, end)
            if road["closed"]:
                return float("inf")
            total_time += road["travel_time"]
        return total_time
    def compare_routes(self, original_route, start, destination):
        updated_route = self.find_route(start, destination)
        original_current_time = self.calculate_route_time(original_route["path"])
        time_saved = None
        if (
            original_current_time != float("inf")
            and updated_route["reachable"]
        ):
            time_saved = max(0,original_current_time - updated_route["travel_time"])
        return {
            "original_route": original_route,
            "updated_route": updated_route,
            "original_current_time": original_current_time,
            "time_saved": time_saved,
            "route_changed": (
                original_route["path"] != updated_route["path"]
            )
        }
