
import plotly.graph_objects as go


# Coastal Drive map colors
TEAL = "#087E8B"
CLEAR_ROAD = "#CEDDE2"
MODERATE_TRAFFIC = "#E9AD58"
HEAVY_TRAFFIC = "#E67E32"
CLOSED_ROAD = "#DC5353"
TEXT_COLOR = "#193D4A"


def get_route_edges(path):
    edges = set()

    for index in range(len(path) - 1):
        edges.add(
            frozenset([path[index], path[index + 1]])
        )

    return edges


def draw_network(network, original_path, updated_path,
                 start, destination):

    figure = go.Figure()

    positions = {
        node: network.graph.nodes[node]["pos"]
        for node in network.get_intersections()
    }

    original_edges = get_route_edges(original_path)
    updated_edges = get_route_edges(updated_path)

    # Draw roads based on their current traffic conditions
    for first, second, road in network.get_roads():

        x1, y1 = positions[first]
        x2, y2 = positions[second]

        edge = frozenset([first, second])

        color = CLEAR_ROAD
        width = 6
        dash = "solid"

        if road["closed"]:
            color = CLOSED_ROAD
            width = 5
            dash = "dash"

        elif road["congestion"] >= 2:
            color = HEAVY_TRAFFIC

        elif road["congestion"] > 1:
            color = MODERATE_TRAFFIC

        # Highlight the previous route if it has changed
        if edge in original_edges and edge not in updated_edges:
            width = 7
            dash = "dash"

        road_details = (
            f"{first} ↔ {second}<br>"
            f"Distance: {road['distance']} km<br>"
            f"Travel time: {road['travel_time']:.1f} min<br>"
            f"Congestion: {road['congestion']}x<br>"
            f"Closed: {'Yes' if road['closed'] else 'No'}"
        )

        figure.add_trace(
            go.Scatter(
                x=[x1, x2],
                y=[y1, y2],
                mode="lines",
                line=dict(
                    color=color,
                    width=width,
                    dash=dash
                ),
                hovertext=road_details,
                hoverinfo="text",
                showlegend=False
            )
        )

    # Draw the recommended route above the other roads
    for first, second, road in network.get_roads():

        edge = frozenset([first, second])

        if edge in updated_edges and not road["closed"]:

            x1, y1 = positions[first]
            x2, y2 = positions[second]

            figure.add_trace(
                go.Scatter(
                    x=[x1, x2],
                    y=[y1, y2],
                    mode="lines",
                    line=dict(
                        color=TEAL,
                        width=9
                    ),
                    hoverinfo="skip",
                    showlegend=False
                )
            )

    # Add travel time labels
    for first, second, road in network.get_roads():

        x1, y1 = positions[first]
        x2, y2 = positions[second]

        figure.add_annotation(
            x=(x1 + x2) / 2,
            y=(y1 + y2) / 2,
            text=(
                "Closed"
                if road["closed"]
                else f"{road['travel_time']:.1f} min"
            ),
            showarrow=False,
            font=dict(
                size=11,
                color=TEXT_COLOR
            ),
            bgcolor="#FFFFFF",
            bordercolor="#D5E8EC",
            borderwidth=1,
            borderpad=3
        )

    # Draw intersections and destination markers
    for node, (x, y) in positions.items():

        color = "#FFFFFF"
        size = 16
        border_color = TEAL

        if node == start:
            color = TEAL
            size = 24

        elif node == destination:
            color = "#FFB86B"
            size = 24

        figure.add_trace(
            go.Scatter(
                x=[x],
                y=[y],
                mode="markers+text",
                text=[node],
                textposition="top center",
                textfont=dict(
                    size=13,
                    color=TEXT_COLOR
                ),
                marker=dict(
                    size=size,
                    color=color,
                    line=dict(
                        width=3,
                        color=border_color
                    )
                ),
                hoverinfo="text",
                showlegend=False
            )
        )

    # Map legend
    legend_items = [
        ("Recommended route", TEAL, "solid"),
        ("Clear road", CLEAR_ROAD, "solid"),
        ("Moderate traffic", MODERATE_TRAFFIC, "solid"),
        ("Heavy traffic", HEAVY_TRAFFIC, "solid"),
        ("Closed road", CLOSED_ROAD, "dash"),
        ("Previous route", "#94A3B8", "dash")
    ]

    for label, color, dash in legend_items:

        figure.add_trace(
            go.Scatter(
                x=[None],
                y=[None],
                mode="lines",
                name=label,
                line=dict(
                    color=color,
                    width=5,
                    dash=dash
                ),
                hoverinfo="skip",
                showlegend=True
            )
        )

    figure.update_layout(
        height=500,
        margin=dict(l=45, r=45, t=45, b=30),
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        hovermode="closest",
        plot_bgcolor="#F4FAFC",
        paper_bgcolor="#F4FAFC",
        font=dict(color=TEXT_COLOR),
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.08,
            xanchor="center",
            x=0.5,
            font=dict(size=11),
            itemclick=False,
            itemdoubleclick=False
        )
    )

    return figure
