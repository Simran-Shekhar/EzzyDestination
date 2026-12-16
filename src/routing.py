import heapq
def dijkstra(road_network, start, destination):
    """Find the fastest available route using Dijkstra's algorithm."""
    if not road_network.has_intersection(start):
        raise ValueError("Starting intersection does not exist.")
    if not road_network.has_intersection(destination):
        raise ValueError("Destination intersection does not exist.")
    distances = {intersection: float("inf")
        for intersection in road_network.get_intersections()}
    previous = {}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_time, current = heapq.heappop(priority_queue)
        if current_time > distances[current]:
            continue
        if current == destination:
            break
        for neighbor in road_network.get_neighbors(current):
            road = road_network.get_road(current, neighbor)
            if road["closed"]:
                continue
            new_time = current_time + road["travel_time"]
            if new_time < distances[neighbor]:
                distances[neighbor] = new_time
                previous[neighbor] = current

                heapq.heappush( priority_queue,(new_time, neighbor))
    if distances[destination] == float("inf"):
        return [], float("inf")
    path = []
    current = destination
    while current != start:
        path.append(current)
        current = previous[current]
    path.append(start)
    path.reverse()
    return path, distances[destination]
