"""
Synthetic Trust Network Generator.

Programmatically creates a trust network of 50 nodes and 120 weighted
edges using NetworkX, simulating inter-entity trust relationships.
"""

import networkx as nx
import numpy as np


def generate_trust_network(
    n_nodes: int = 50,
    n_edges: int = 120,
    random_state: int = 42,
) -> nx.Graph:
    """
    Generate a synthetic trust network with random trust-score edge weights.

    Parameters
    ----------
    n_nodes : int
        Number of nodes in the network.
    n_edges : int
        Number of edges to create.
    random_state : int
        Seed for reproducibility.

    Returns
    -------
    nx.Graph
        Undirected graph with 'weight' attribute on each edge (trust score 0–1)
        and 'label' attribute on each node.
    """
    rng = np.random.default_rng(random_state)
    G = nx.Graph()

    # Add labeled nodes
    node_labels = {i: f"Entity-{i:02d}" for i in range(n_nodes)}
    G.add_nodes_from(range(n_nodes))
    nx.set_node_attributes(G, node_labels, "label")

    # --- Build edges ---
    # First ensure the graph is connected via a spanning tree
    nodes = list(range(n_nodes))
    rng.shuffle(nodes)
    for i in range(1, n_nodes):
        weight = round(float(rng.uniform(0.1, 1.0)), 3)
        G.add_edge(nodes[i - 1], nodes[i], weight=weight)

    # Add remaining random edges until we reach n_edges
    added = G.number_of_edges()
    all_possible = [(i, j) for i in range(n_nodes) for j in range(i + 1, n_nodes)]
    rng.shuffle(all_possible)

    for u, v in all_possible:
        if added >= n_edges:
            break
        if not G.has_edge(u, v):
            weight = round(float(rng.uniform(0.0, 1.0)), 3)
            G.add_edge(u, v, weight=weight)
            added += 1

    return G


if __name__ == "__main__":
    G = generate_trust_network()
    print(f"Nodes: {G.number_of_nodes()}")
    print(f"Edges: {G.number_of_edges()}")
    print(f"Sample edges: {list(G.edges(data=True))[:5]}")
