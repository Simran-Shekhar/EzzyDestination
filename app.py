from pathlib import Path
import math
from src.simulation import TrafficSimulation
from src.visualization import draw_network
import streamlit as st

from src.scenarios import (
    create_city_network,
    create_stadium_network,
    apply_rush_hour,
    apply_game_day
)
st.set_page_config(
    page_title="EzzyDestination",
    page_icon="🚗",
    layout="wide"
)


def format_time(minutes):
    if not math.isfinite(minutes):
        return "Unavailable"

    return f"{minutes:.1f} min"


def format_route(path):
    if not path:
        return "No available route"

    return " → ".join(path)

# Application header and styling

assets = Path(__file__).resolve().parent / "assets"

styles = (assets / "styles.css").read_text(encoding="utf-8")
header = (assets / "header.html").read_text(encoding="utf-8")

st.markdown(f"<style>{styles}</style>", unsafe_allow_html=True)
st.html(header)

# Simulation settings

st.sidebar.header("Plan your journey")

scenario = st.sidebar.selectbox(
    "Choose an environment",
    ["City commute", "Game day"]
)

if scenario == "City commute":
    network = create_city_network()
    default_start = "Home"
    default_destination = "Office"
else:
    network = create_stadium_network()
    default_start = "Highway"
    default_destination = "Stadium"

simulation = TrafficSimulation(network)

locations = network.get_intersections()

start = st.sidebar.selectbox(
    "Starting location",
    locations,
    index=locations.index(default_start),
    key=f"start_{scenario}"
)

destination = st.sidebar.selectbox(
    "Destination",
    locations,
    index=locations.index(default_destination),
    key=f"destination_{scenario}"
)

st.sidebar.divider()

st.sidebar.header("Traffic conditions")

traffic_condition = st.sidebar.radio(
    "Select a traffic scenario",
    ["Normal traffic", "Heavy traffic"]
)

original_route = simulation.find_route(
    start, destination
)

if traffic_condition == "Heavy traffic":

    if scenario == "City commute":
        apply_rush_hour(network)
    else:
        apply_game_day(network)


# Custom road incidents

st.sidebar.subheader("Simulate a road incident")

roads = [
    (first, second)
    for first, second, road in network.get_roads()
]

selected_road = st.sidebar.selectbox(
    "Select a road",
    roads,
    format_func=lambda road: f"{road[0]} ↔ {road[1]}",
    key=f"road_{scenario}"
)

incident = st.sidebar.radio(
    "Incident type",
    ["None", "Traffic congestion", "Road closure"]
)

if incident == "Traffic congestion":

    congestion = st.sidebar.slider(
        "Congestion factor",
        min_value=1.0,
        max_value=5.0,
        value=3.0,
        step=0.5
    )

    simulation.traffic.set_congestion(
        selected_road[0],
        selected_road[1],
        congestion
    )

elif incident == "Road closure":

    simulation.traffic.close_road(
        selected_road[0],
        selected_road[1]
    )


# Calculate the recommended route

result = simulation.compare_routes(
    original_route,
    start,
    destination
)

updated_route = result["updated_route"]

st.subheader(f"{start} → {destination}")

first, second, third, fourth = st.columns(4)

first.metric(
    "Normal travel time",
    format_time(original_route["travel_time"])
)

second.metric(
    "Original route now",
    format_time(result["original_current_time"])
)

third.metric(
    "Recommended ETA",
    format_time(updated_route["travel_time"])
)

time_saved = result["time_saved"]

fourth.metric(
    "Time saved by rerouting",
    "N/A" if time_saved is None
    else format_time(time_saved)
)


# Road network visualization

map_column, details_column = st.columns([2, 1])

with map_column:

    st.subheader("Route explorer")

    figure = draw_network(
        network,
        original_route["path"],
        updated_route["path"],
        start,
        destination
    )

    st.plotly_chart(
        figure,
        use_container_width=True
    )

    st.caption("Hover over a road to explore its distance, "
    "travel time and traffic conditions. "
    "Dashed roads indicate closures or previous routes.")


with details_column:

    st.subheader("Journey details")

    if not updated_route["reachable"]:
        st.error("No available route to your destination.")

    elif result["route_changed"]:
        st.success("An alternative route has been found.")

    else:
        st.info("Your original route remains optimal.")

    st.markdown("**Original route**")

    st.write(
        format_route(original_route["path"])
    )

    st.markdown("**Recommended route**")

    st.write(
        format_route(updated_route["path"])
    )

    if updated_route["reachable"]:

        st.metric(
            "Recommended route distance",
            f"{updated_route['distance']:.1f} km"
        )

        st.metric(
            "Road segments",
            len(updated_route["path"]) - 1
        )


# Road conditions table

st.divider()

st.subheader("Traffic overview")

traffic_data = []

for first, second, road in network.get_roads():

    traffic_data.append({
        "Road": f"{first} ↔ {second}",
        "Distance (km)": road["distance"],
        "Normal time (min)": round(
            road["base_travel_time"], 2
        ),
        "Current time (min)": (
            "Closed" if road["closed"]
            else f"{road['travel_time']:.2f}"
        ),
        "Congestion": f"{road['congestion']}x",
        "Status": simulation.traffic.get_traffic_status(
            first, second
        )
    })

st.dataframe(
    traffic_data,
    use_container_width=True,
    hide_index=True
)

st.divider()

st.caption(
    "EzzyDestination | Inspired by a VANET-based "
    "traffic management system design. "
    "All road networks and traffic data are simulated."
)
