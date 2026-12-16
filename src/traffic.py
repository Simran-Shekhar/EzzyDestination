import math
class TrafficManager:
    """Manages traffic conditions and road incidents."""
    def __init__(self, road_network):
        self.road_network = road_network
    def set_congestion(self, start, end, congestion):
        if not self.road_network.has_road(start, end):
            raise ValueError("Road does not exist.")
        if not math.isfinite(congestion) or congestion < 1:
            raise ValueError("Congestion factor must be at least 1 and finite.")
        road = self.road_network.get_road(start, end)
        road["congestion"] = congestion
        road["travel_time"] = (road["base_travel_time"] * congestion )
    def close_road(self, start, end):
        if not self.road_network.has_road(start, end):
            raise ValueError("Road does not exist.")
        road = self.road_network.get_road(start, end)
        road["closed"] = True
    def reopen_road(self, start, end):
        if not self.road_network.has_road(start, end):
            raise ValueError("Road does not exist.")
        road = self.road_network.get_road(start, end)
        road["closed"] = False
    def reset_traffic(self):
        for start, end, road in self.road_network.get_roads():
            road["congestion"] = 1.0
            road["travel_time"] = road["base_travel_time"]
            road["closed"] = False
    def get_traffic_status(self, start, end):
        if not self.road_network.has_road(start, end):
            raise ValueError("Road does not exist.")
        road = self.road_network.get_road(start, end)
        if road["closed"]:
            return "Closed"
        elif road["congestion"] >= 3:
            return "Severe traffic"
        elif road["congestion"] >= 2:
            return "Heavy traffic"
        elif road["congestion"] > 1:
            return "Moderate traffic"
        else:
            return "Clear"
