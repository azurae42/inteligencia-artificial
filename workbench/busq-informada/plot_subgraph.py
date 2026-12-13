import matplotlib.pyplot as plt
import networkx as nx
from romania.map import romania_map  # Change to `from map import romania_map` if needed

graph = romania_map()

# Relevant subgraph cities (chosen path + main alternative branches)
subgraph_cities = [
    "Lugoj",
    "Mehadia",
    "Drobeta",
    "Craiova",
    "Pitesti",
    "Bucharest",
    "Urziceni",
    "Hirsova",
    "Timisoara",
    "Arad",
    "Sibiu",
    "Rimnicu Vilcea",
    "Fagaras",
]

# Euclidean heuristic values h(n) to Hirsova from 02_heuristics.py
h_values = {
    "Hirsova": 0,
    "Urziceni": 78,
    "Bucharest": 136,
    "Pitesti": 215,
    "Fagaras": 249,
    "Craiova": 288,
    "Rimnicu Vilcea": 307,
    "Sibiu": 344,
    "Mehadia": 366,
    "Lugoj": 370,
    "Drobeta": 373,
    "Timisoara": 444,
    "Arad": 465,
}

# Approximate AIMA Figure 3.2 coordinates
pos = {
    "Arad": (0.8, 4.3),
    "Timisoara": (0.9, 3.1),
    "Lugoj": (1.8, 2.6),
    "Mehadia": (1.9, 1.8),
    "Drobeta": (1.8, 1.0),
    "Craiova": (3.3, 0.9),
    "Sibiu": (2.5, 3.7),
    "Rimnicu Vilcea": (3.0, 2.7),
    "Fagaras": (4.1, 3.8),
    "Pitesti": (4.3, 2.0),
    "Bucharest": (5.6, 1.3),
    "Urziceni": (6.7, 1.6),
    "Hirsova": (7.9, 1.6),
}

G = nx.Graph()
for city in subgraph_cities:
    G.add_node(city)

for u in subgraph_cities:
    for v, cost in graph.neighbors(u):
        if v in subgraph_cities and not G.has_edge(u, v):
            G.add_edge(u, v, weight=cost)

solution_edges = {
    tuple(sorted(("Lugoj", "Mehadia"))),
    tuple(sorted(("Mehadia", "Drobeta"))),
    tuple(sorted(("Drobeta", "Craiova"))),
    tuple(sorted(("Craiova", "Pitesti"))),
    tuple(sorted(("Pitesti", "Bucharest"))),
    tuple(sorted(("Bucharest", "Urziceni"))),
    tuple(sorted(("Urziceni", "Hirsova"))),
}

other_edges = [e for e in G.edges() if tuple(sorted(e)) not in solution_edges]
sol_edges_list = [e for e in G.edges() if tuple(sorted(e)) in solution_edges]

fig, ax = plt.subplots(figsize=(11, 6.5))

node_colors = []
for node in G.nodes():
    if node == "Lugoj":
        node_colors.append("#4CAF50")  # Start
    elif node == "Hirsova":
        node_colors.append("#E53935")  # Goal
    elif node in {"Mehadia", "Drobeta", "Craiova", "Pitesti", "Bucharest", "Urziceni"}:
        node_colors.append("#64B5F6")  # Optimal path nodes
    else:
        node_colors.append("#ECEFF1")  # Unchosen branches

nx.draw_networkx_nodes(
    G, pos, node_color=node_colors, node_size=1300, edgecolors="#263238", linewidths=1.5, ax=ax
)

nx.draw_networkx_edges(
    G, pos, edgelist=other_edges, width=1.8, edge_color="#B0BEC5", style="dashed", label="Ramas alternativas", ax=ax
)
nx.draw_networkx_edges(
    G,
    pos,
    edgelist=sol_edges_list,
    width=3.5,
    edge_color="#1E88E5",
    label="Ruta Greedy y A* (7 saltos, 687 km)",
    ax=ax,
)

# Node labels with h(n)
labels = {city: f"{city}\n(h={h_values[city]})" for city in G.nodes()}
label_pos = {k: (v[0], v[1] + 0.28) for k, v in pos.items()}
nx.draw_networkx_labels(G, label_pos, labels=labels, font_size=8.5, font_weight="bold", ax=ax)

# Edge labels (km)
edge_labels = {(u, v): f"{d['weight']} km" for u, v, d in G.edges(data=True)}
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8, font_color="#222222", ax=ax)

ax.set_title("Subgrafo Relevante: Lugoj → Hirsova (km y heurística Euclidiana h(n))", fontsize=13, fontweight="bold", pad=15)
ax.legend(loc="upper right", frameon=True, fontsize=9)
ax.margins(0.15)
plt.axis("off")
plt.tight_layout()
plt.savefig("image.png", dpi=300)
print("Saved image.png successfully.")