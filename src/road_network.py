import math
import networkx as nx
class RoadNetwork:
    """Represents a network of intersections n connecting roads."""
    def __init__(self):
        self.graph = nx.Graph()
    def add_intersection(self, name, x, y):
        self.graph.add_node(name, pos=(x, y))
    def add_road(self, start, end, distance, speed_limit):
        if start not in self.graph or end not in self.graph:
            raise ValueError("Both intersections must exist.")
        if start == end:
            raise ValueError("A road must connect different intersections.")
        if not math.isfinite(distance) or distance <= 0:
            raise ValueError("Distance must be positive and finite.")
        if not math.isfinite(speed_limit) or speed_limit <= 0:
            raise ValueError("Speed limit must be positive and finite.")
        travel_time = (distance / speed_limit) * 60

        self.graph.add_edge(
            start,
            end,
            distance=distance,
            speed_limit=speed_limit,
            base_travel_time=travel_time,
            travel_time=travel_time,
            congestion=1.0,
            closed=False
        )
    def get_neighbors(self, intersection):
        return list(self.graph.neighbors(intersection))
    def get_road(self, start, end):
        return self.graph[start][end]
    def get_intersections(self):
        return list(self.graph.nodes)
    def get_roads(self):
        return list(self.graph.edges(data=True))
    def has_intersection(self, name):
        return self.graph.has_node(name)
    def has_road(self, start, end):
        return self.graph.has_edge(start, end)
