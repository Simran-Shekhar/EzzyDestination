
import pytest

from src.road_network import RoadNetwork
from src.traffic import TrafficManager
from src.routing import dijkstra


@pytest.fixture
def traffic():
    network = RoadNetwork()

    network.add_intersection("A", 0, 0)
    network.add_intersection("B", 1, 1)
    network.add_intersection("C", 2, 0)

    network.add_road("A", "B", 5, 60)
    network.add_road("B", "C", 5, 60)
    network.add_road("A", "C", 15, 60)

    return TrafficManager(network)


def test_set_congestion(traffic):
    traffic.set_congestion("A", "B", 2)

    road = traffic.road_network.get_road("A", "B")

    assert road["congestion"] == 2
    assert road["travel_time"] == pytest.approx(10)


def test_update_congestion(traffic):
    traffic.set_congestion("A", "B", 2)
    traffic.set_congestion("A", "B", 3)

    road = traffic.road_network.get_road("A", "B")

    assert road["travel_time"] == pytest.approx(15)


def test_close_road(traffic):
    traffic.close_road("A", "B")

    road = traffic.road_network.get_road("A", "B")

    assert road["closed"] is True


def test_reopen_road(traffic):
    traffic.close_road("A", "B")
    traffic.reopen_road("A", "B")

    road = traffic.road_network.get_road("A", "B")

    assert road["closed"] is False


def test_reset_traffic(traffic):
    traffic.set_congestion("A", "B", 3)
    traffic.close_road("B", "C")

    traffic.reset_traffic()

    for start, end, road in traffic.road_network.get_roads():
        assert road["congestion"] == 1
        assert road["closed"] is False
        assert road["travel_time"] == road["base_travel_time"]


@pytest.mark.parametrize(
    "congestion",
    [0, -1, 0.5, float("inf"), float("nan")]
)
def test_invalid_congestion(traffic, congestion):
    with pytest.raises(ValueError):
        traffic.set_congestion("A", "B", congestion)


def test_invalid_road(traffic):
    with pytest.raises(ValueError):
        traffic.close_road("A", "X")


@pytest.mark.parametrize(
    "congestion, expected_status",
    [
        (1, "Clear"),
        (1.5, "Moderate traffic"),
        (2, "Heavy traffic"),
        (3, "Severe traffic")
    ]
)
def test_traffic_status(traffic, congestion, expected_status):
    traffic.set_congestion("A", "B", congestion)

    assert traffic.get_traffic_status(
        "A", "B"
    ) == expected_status


def test_closed_road_status(traffic):
    traffic.close_road("A", "B")

    assert traffic.get_traffic_status("A", "B") == "Closed"


def test_rerouting_due_to_congestion(traffic):
    network = traffic.road_network

    original_path, original_time = dijkstra(network, "A", "C")

    assert original_path == ["A", "B", "C"]
    assert original_time == pytest.approx(10)

    traffic.set_congestion("A", "B", 3)

    new_path, new_time = dijkstra(network, "A", "C")

    assert new_path == ["A", "C"]
    assert new_time == pytest.approx(15)


def test_rerouting_due_to_closure(traffic):
    traffic.close_road("A", "B")

    path, travel_time = dijkstra(
        traffic.road_network, "A", "C"
    )
    assert path == ["A", "C"]
    assert travel_time == pytest.approx(15)
