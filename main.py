"""
Trust Network Analysis — Main Pipeline
========================================
End-to-end pipeline for generating a synthetic trust network, running
PageRank and community detection, and producing visual reports.

Usage:
    python main.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from src.generate_network import generate_trust_network
from src.analyze import (
    compute_pagerank,
    detect_communities,
    get_top_trusted_nodes,
    get_community_summary,
)
from src.visualize import plot_trust_network, plot_pagerank_distribution

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")


def main() -> None:
    print("=" * 60)
    print("  Trust Network Analysis — Pipeline Execution")
    print("=" * 60)

    # ------------------------------------------------------------------
    # 1. Network Generation
    # ------------------------------------------------------------------
    print("\n[1/4] Generating synthetic trust network …")
    G = generate_trust_network(n_nodes=50, n_edges=120, random_state=42)
    print(f"      → Nodes: {G.number_of_nodes()}")
    print(f"      → Edges: {G.number_of_edges()}")
    print(f"      → Connected: {__import__('networkx').is_connected(G)}")

    # ------------------------------------------------------------------
    # 2. PageRank
    # ------------------------------------------------------------------
    print("\n[2/4] Computing PageRank …")
    pagerank = compute_pagerank(G)
    top_nodes = get_top_trusted_nodes(pagerank, G, top_n=5)

    print("\n      Top 5 Most Trusted Nodes:")
    print(f"      {'Rank':<6}{'Label':<16}{'PageRank':<12}{'Degree':<8}")
    print(f"      {'─'*42}")
    for i, node_info in enumerate(top_nodes, 1):
        print(
            f"      {i:<6}{node_info['label']:<16}"
            f"{node_info['pagerank']:<12.6f}{node_info['degree']:<8}"
        )

    # ------------------------------------------------------------------
    # 3. Community Detection
    # ------------------------------------------------------------------
    print("\n[3/4] Detecting communities (greedy modularity) …")
    communities = detect_communities(G)
    community_summary = get_community_summary(communities, G)

    print(f"\n      Detected {len(communities)} communities:")
    print(f"      {'ID':<6}{'Size':<8}{'Edges':<10}{'Avg Trust':<12}")
    print(f"      {'─'*36}")
    for cs in community_summary:
        print(
            f"      {cs['community_id']:<6}{cs['size']:<8}"
            f"{cs['internal_edges']:<10}{cs['avg_trust_score']:<12.4f}"
        )

    # ------------------------------------------------------------------
    # 4. Visualization
    # ------------------------------------------------------------------
    print("\n[4/4] Generating visualizations …")
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    p1 = plot_trust_network(G, pagerank, communities, OUTPUT_DIR)
    print(f"      → Saved: {p1}")

    p2 = plot_pagerank_distribution(pagerank, OUTPUT_DIR)
    print(f"      → Saved: {p2}")

    print("\n" + "=" * 60)
    print("  Pipeline complete. All outputs saved to ./outputs/")
    print("=" * 60)


if __name__ == "__main__":
    main()
