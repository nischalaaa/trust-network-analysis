"""
Network Analysis Module.

Runs PageRank and community detection (greedy modularity) on the trust
network, producing ranked trust scores and community assignments.
"""

import networkx as nx
from networkx.algorithms.community import greedy_modularity_communities


def compute_pagerank(G: nx.Graph, alpha: float = 0.85) -> dict[int, float]:
    """
    Compute PageRank scores using trust-score edge weights.

    Parameters
    ----------
    G : nx.Graph
        Trust network with 'weight' edge attributes.
    alpha : float
        Damping factor.

    Returns
    -------
    dict
        Node → PageRank score mapping.
    """
    return nx.pagerank(G, alpha=alpha, weight="weight")


def detect_communities(G: nx.Graph) -> list[set]:
    """
    Detect communities using greedy modularity optimization.

    Parameters
    ----------
    G : nx.Graph
        Trust network.

    Returns
    -------
    list[set]
        List of node sets, one per community.
    """
    communities = greedy_modularity_communities(G, weight="weight")
    return [set(c) for c in communities]


def get_top_trusted_nodes(pagerank: dict, G: nx.Graph, top_n: int = 5) -> list[dict]:
    """
    Return the top-N most trusted nodes by PageRank score.

    Parameters
    ----------
    pagerank : dict
        Node → PageRank score.
    G : nx.Graph
        Trust network (for label lookup).
    top_n : int
        Number of top nodes to return.

    Returns
    -------
    list[dict]
        Sorted list of dicts with keys: node, label, pagerank, degree.
    """
    ranked = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)[:top_n]
    labels = nx.get_node_attributes(G, "label")
    return [
        {
            "node": node,
            "label": labels.get(node, f"Node-{node}"),
            "pagerank": round(score, 6),
            "degree": G.degree(node),
        }
        for node, score in ranked
    ]


def get_community_summary(communities: list[set], G: nx.Graph) -> list[dict]:
    """
    Produce a summary for each detected community.

    Parameters
    ----------
    communities : list[set]
        Community membership sets.
    G : nx.Graph
        Trust network.

    Returns
    -------
    list[dict]
        Per-community summary with size, internal edge count,
        and average trust score.
    """
    summaries = []
    labels = nx.get_node_attributes(G, "label")
    for idx, members in enumerate(communities):
        subgraph = G.subgraph(members)
        weights = [d["weight"] for _, _, d in subgraph.edges(data=True)]
        summaries.append(
            {
                "community_id": idx,
                "size": len(members),
                "internal_edges": subgraph.number_of_edges(),
                "avg_trust_score": round(sum(weights) / max(len(weights), 1), 4),
                "members": sorted([labels.get(n, str(n)) for n in members]),
            }
        )
    return sorted(summaries, key=lambda x: x["size"], reverse=True)
