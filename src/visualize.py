"""
Visualization Module for Trust Network Analysis.

Produces publication-quality network graph with nodes sized by PageRank
score and color-coded by community membership.
"""

import os

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx
import numpy as np


# ---------------------------------------------------------------------------
# Style Configuration
# ---------------------------------------------------------------------------
plt.rcParams.update(
    {
        "figure.facecolor": "#0f1117",
        "axes.facecolor": "#0f1117",
        "axes.edgecolor": "#30363d",
        "axes.labelcolor": "#c9d1d9",
        "text.color": "#c9d1d9",
        "xtick.color": "#8b949e",
        "ytick.color": "#8b949e",
        "font.family": "sans-serif",
        "font.size": 11,
    }
)

COMMUNITY_PALETTE = [
    "#58a6ff",   # blue
    "#f78166",   # orange
    "#3fb950",   # green
    "#d2a8ff",   # purple
    "#f0883e",   # amber
    "#a5d6ff",   # light blue
    "#ffa657",   # peach
    "#7ee787",   # light green
    "#ff7b72",   # salmon
    "#79c0ff",   # sky
]


def _build_color_map(communities: list[set], n_nodes: int) -> list[str]:
    """Assign a color to each node based on community membership."""
    node_colors = ["#8b949e"] * n_nodes  # fallback gray
    for idx, members in enumerate(communities):
        color = COMMUNITY_PALETTE[idx % len(COMMUNITY_PALETTE)]
        for node in members:
            node_colors[node] = color
    return node_colors


def plot_trust_network(
    G: nx.Graph,
    pagerank: dict,
    communities: list[set],
    output_dir: str = "outputs",
) -> str:
    """
    Render the full trust network with PageRank-sized nodes and
    community-colored clusters.

    Parameters
    ----------
    G : nx.Graph
        Trust network.
    pagerank : dict
        Node → PageRank score.
    communities : list[set]
        Detected communities.
    output_dir : str
        Directory to save the plot.

    Returns
    -------
    str
        Path to saved image.
    """
    os.makedirs(output_dir, exist_ok=True)

    fig, ax = plt.subplots(figsize=(14, 10))

    # Layout
    pos = nx.spring_layout(G, seed=42, k=1.8, iterations=80, weight="weight")

    # Node sizes proportional to PageRank (scaled for visibility)
    pr_values = np.array([pagerank.get(n, 0) for n in G.nodes()])
    node_sizes = 300 + (pr_values / pr_values.max()) * 2200

    # Colors
    node_colors = _build_color_map(communities, G.number_of_nodes())

    # Edge widths proportional to trust score
    edge_weights = [G[u][v]["weight"] for u, v in G.edges()]
    edge_widths = [0.3 + w * 1.5 for w in edge_weights]

    # Draw edges
    nx.draw_networkx_edges(
        G, pos, ax=ax,
        width=edge_widths, edge_color="#30363d", alpha=0.45,
    )

    # Draw nodes
    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_size=node_sizes,
        node_color=node_colors,
        edgecolors="#c9d1d9",
        linewidths=0.6,
        alpha=0.9,
    )

    # Labels for top-10 nodes only (avoid clutter)
    top_nodes = sorted(pagerank, key=pagerank.get, reverse=True)[:10]
    labels = nx.get_node_attributes(G, "label")
    label_subset = {n: labels[n].replace("Entity-", "E") for n in top_nodes}
    nx.draw_networkx_labels(
        G, pos, labels=label_subset, ax=ax,
        font_size=8, font_color="white", font_weight="bold",
    )

    # Legend
    patches = []
    for idx, _ in enumerate(communities):
        color = COMMUNITY_PALETTE[idx % len(COMMUNITY_PALETTE)]
        patches.append(mpatches.Patch(color=color, label=f"Community {idx}"))
    ax.legend(
        handles=patches, loc="upper left", fontsize=9,
        framealpha=0.6, facecolor="#161b22", edgecolor="#30363d",
        labelcolor="#c9d1d9",
    )

    ax.set_title(
        "Trust Network — PageRank Node Sizing & Community Coloring",
        fontsize=15, pad=16,
    )
    ax.axis("off")

    path = os.path.join(output_dir, "trust_network.png")
    fig.tight_layout()
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path


def plot_pagerank_distribution(pagerank: dict, output_dir: str = "outputs") -> str:
    """
    Bar chart of PageRank scores for all nodes (sorted descending).
    """
    os.makedirs(output_dir, exist_ok=True)

    sorted_pr = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)
    nodes = [f"E{n:02d}" for n, _ in sorted_pr]
    scores = [s for _, s in sorted_pr]

    fig, ax = plt.subplots(figsize=(14, 5))
    colors = ["#58a6ff" if i < 5 else "#30363d" for i in range(len(scores))]
    ax.bar(range(len(scores)), scores, color=colors, edgecolor="#21262d", width=0.7)

    ax.set_xticks(range(len(nodes)))
    ax.set_xticklabels(nodes, fontsize=7, rotation=90)
    ax.set_xlabel("Node", fontsize=12, labelpad=10)
    ax.set_ylabel("PageRank Score", fontsize=12, labelpad=10)
    ax.set_title("PageRank Distribution (Top 5 Highlighted)", fontsize=14, pad=14)
    ax.grid(axis="y", linestyle="--", alpha=0.3)

    path = os.path.join(output_dir, "pagerank_distribution.png")
    fig.tight_layout()
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path
