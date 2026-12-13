import matplotlib.pyplot as plt
import networkx as nx
from romania.map import romania_map  # Change to `from map import romania_map` if needed

# Load graph from map.py
graph = romania_map()

# Relevant subgraph cities appearing in your BFS/UCS/DFS/DLS/IDS paths
subgraph_cities = [
    "Zerind",
    "Arad",
    "Sibiu",
    "Fagaras",
    "Rimnicu Vilcea",
    "Pitesti",
    "Bucharest",
    "Urziceni",
]

# Approximate AIMA Figure 3.2 coordinates for clean visual layout
pos = {
    "Zerind": (1.0, 5.2),
    "Arad": (0.8, 4.2),
    "Sibiu": (2.5, 3.6),
    "Fagaras": (4.0, 3.7),
    "Rimnicu Vilcea": (3.0, 2.6),
    "Pitesti": (4.3, 2.0),
    "Bucharest": (5.6, 1.3),
    "Urziceni": (6.7, 1.6),
}

# Build NetworkX subgraph
G = nx.Graph()
for city in subgraph_cities:
    G.add_node(city)

for u in subgraph_cities:
    for v, cost in graph.neighbors(u):
        if v in subgraph_cities and not G.has_edge(u, v):
            G.add_edge(u, v, weight=cost)

# Define edges for the two distinct paths found
path_5_hops = {
    ("Zerind", "Arad"),
    ("Arad", "Sibiu"),
    ("Sibiu", "Fagaras"),
    ("Fagaras", "Bucharest"),
    ("Bucharest", "Urziceni"),
}

path_ucs = {
    ("Zerind", "Arad"),
    ("Arad", "Sibiu"),
    ("Sibiu", "Rimnicu Vilcea"),
    ("Rimnicu Vilcea", "Pitesti"),
    ("Pitesti", "Bucharest"),
    ("Bucharest", "Urziceni"),
}


def normalize_edge(u, v):
    return tuple(sorted((u, v)))


shared_edges = {normalize_edge(*e) for e in path_5_hops & path_ucs}
bfs_only_edges = {normalize_edge(*e) for e in path_5_hops - path_ucs}
ucs_only_edges = {normalize_edge(*e) for e in path_ucs - path_5_hops}

fig, ax = plt.subplots(figsize=(10, 6))

# Node styling: highlight Start (Zerind) and Goal (Urziceni)
node_colors = []
for node in G.nodes():
    if node == "Zerind":
        node_colors.append("#4CAF50")  # Green for Start
    elif node == "Urziceni":
        node_colors.append("#E53935")  # Red for Goal
    else:
        node_colors.append("#90CAF9")  # Light blue for intermediate nodes

nx.draw_networkx_nodes(
    G, pos, node_color=node_colors, node_size=1400, edgecolors="#263238", linewidths=1.5, ax=ax
)

# Draw edges color-coded by route
nx.draw_networkx_edges(
    G, pos, edgelist=list(shared_edges), width=3.5, edge_color="#37474F", label="Ruta compartida", ax=ax
)
nx.draw_networkx_edges(
    G,
    pos,
    edgelist=list(bfs_only_edges),
    width=3.0,
    edge_color="#1E88E5",
    style="dashed",
    label="BFS / DFS / DLS / IDS (5 saltos, 610 km)",
    ax=ax,
)
nx.draw_networkx_edges(
    G,
    pos,
    edgelist=list(ucs_only_edges),
    width=3.0,
    edge_color="#FB8C00",
    label="UCS Óptimo (6 saltos, 578 km)",
    ax=ax,
)

# Node labels (offset slightly above nodes so they don't overlap edges)
label_pos = {k: (v[0], v[1] + 0.25) for k, v in pos.items()}
nx.draw_networkx_labels(G, label_pos, font_size=10, font_weight="bold", ax=ax)

# Edge weight labels (km)
edge_labels = {(u, v): f"{d['weight']} km" for u, v, d in G.edges(data=True)}
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9, font_color="#111111", ax=ax)

ax.set_title("Subgrafo Relevante: Zerind → Urziceni (Mapa de Rumania)", fontsize=13, fontweight="bold", pad=15)
ax.legend(loc="lower left", frameon=True, fontsize=9)
ax.margins(0.15)
plt.axis("off")
plt.tight_layout()
plt.savefig("image.png", dpi=300)
print("Saved image.png successfully.")