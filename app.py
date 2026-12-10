
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import math

st.set_page_config(
    page_title="UMBC Campus Navigation",
    page_icon="📍",
    layout="wide"
)

st.title("UMBC Campus Navigation System")
st.write("Find the shortest route between campus buildings.")

st.info(
    "This project uses a simplified campus model with "
    "illustrative distances, not verified walking directions."
)

campus = nx.Graph()

paths = [
    ("Library", "Commons", 180),
    ("Library", "Fine Arts", 220),
    ("Commons", "University Center", 150),
    ("Commons", "Academic Services", 130),
    ("Commons", "Public Policy", 200),
    ("Fine Arts", "Engineering", 150),
    ("Fine Arts", "University Center", 180),
    ("Engineering", "ITE", 100),
    ("Engineering", "University Center", 120),
    ("University Center", "Sherman Hall", 110),
    ("University Center", "Math and Psychology", 100),
    ("Academic Services", "Math and Psychology", 140),
    ("Math and Psychology", "Sondheim Hall", 120),
    ("Sherman Hall", "ITE", 160),
    ("Sherman Hall", "Administration", 180),
    ("Sondheim Hall", "Administration", 150),
    ("ITE", "RAC", 250),
    ("Administration", "RAC", 130),
    ("Public Policy", "Academic Services", 230)
]

campus.add_weighted_edges_from(paths)

positions = {
    "Library": (1, 5),
    "Commons": (3, 5),
    "Public Policy": (5, 5),
    "Fine Arts": (0, 3.5),
    "Engineering": (0, 2),
    "University Center": (2, 3.5),
    "Academic Services": (5, 3.5),
    "Math and Psychology": (4, 2.5),
    "Sherman Hall": (2, 2),
    "ITE": (0, 0),
    "Sondheim Hall": (4, 1),
    "Administration": (3, -0.5),
    "RAC": (1, -1.5)
}

buildings = sorted(campus.nodes())

st.header("Find Your Route")

col1, col2 = st.columns(2)

with col1:
    start = st.selectbox(
        "Starting Building",
        buildings,
        index=buildings.index("Library")
    )

with col2:
    destination = st.selectbox(
        "Destination Building",
        buildings,
        index=buildings.index("ITE")
    )

walking_speed = st.slider(
    "Walking Speed (meters per minute)",
    min_value=50,
    max_value=100,
    value=80
)

if start == destination:
    st.warning(
        "Please select different starting and destination buildings."
    )

else:
    route = nx.dijkstra_path(
        campus,
        start,
        destination,
        weight="weight"
    )

    distance = nx.dijkstra_path_length(
        campus,
        start,
        destination,
        weight="weight"
    )

    walking_time = math.ceil(
        distance / walking_speed
    )

    st.header("Shortest Route")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Model Distance",
        f"{distance} m"
    )

    col2.metric(
        "Estimated Time",
        f"{walking_time} min"
    )

    col3.metric(
        "Intermediate Buildings",
        max(0, len(route) - 2)
    )

    st.success(" → ".join(route))

    st.header("Route Details")

    for i in range(len(route) - 1):

        current = route[i]
        next_building = route[i + 1]

        segment_distance = campus[
            current
        ][next_building]["weight"]

        st.write(
            f"{i + 1}. {current} → "
            f"{next_building}: "
            f"{segment_distance} meters"
        )

    st.header("Campus Route Diagram")

    fig, ax = plt.subplots(
        figsize=(13, 9)
    )

    nx.draw_networkx_edges(
        campus,
        positions,
        edge_color="gray",
        width=1.5,
        ax=ax
    )

    nx.draw_networkx_nodes(
        campus,
        positions,
        node_color="#FFD200",
        node_size=2200,
        ax=ax
    )

    route_edges = list(
        zip(route, route[1:])
    )

    nx.draw_networkx_edges(
        campus,
        positions,
        edgelist=route_edges,
        edge_color="green",
        width=5,
        ax=ax
    )

    nx.draw_networkx_nodes(
        campus,
        positions,
        nodelist=route,
        node_color="lightgreen",
        node_size=2200,
        ax=ax
    )

    nx.draw_networkx_nodes(
        campus,
        positions,
        nodelist=[start],
        node_color="skyblue",
        node_size=2400,
        ax=ax
    )

    nx.draw_networkx_nodes(
        campus,
        positions,
        nodelist=[destination],
        node_color="salmon",
        node_size=2400,
        ax=ax
    )

    nx.draw_networkx_labels(
        campus,
        positions,
        font_size=9,
        font_weight="bold",
        ax=ax
    )

    edge_labels = nx.get_edge_attributes(
        campus,
        "weight"
    )

    nx.draw_networkx_edge_labels(
        campus,
        positions,
        edge_labels=edge_labels,
        font_size=8,
        ax=ax
    )

    ax.set_title(
        "UMBC Simplified Campus Model",
        fontsize=18
    )

    ax.axis("off")

    st.pyplot(fig)
    plt.close(fig)

    st.caption(
        "Blue: Starting Building | "
        "Red: Destination | "
        "Green: Shortest Route"
    )

st.divider()

st.header("About This Project")

st.write(
    "This application represents campus buildings as "
    "nodes and connections as weighted edges in a graph. "
    "Dijkstra's algorithm calculates the shortest path "
    "between two selected buildings."
)

st.write(
    "Technologies: Python, Streamlit, NetworkX, "
    "Matplotlib and Graph Algorithms."
)

st.markdown(
    "[Official UMBC Campus Map]"
    "(https://umbc.edu/about/visit/directions/)"
)

st.caption(
    "Developed by Kancharla Bansith Reddy | "
    "Computer Science Student at UMBC"
)
