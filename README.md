# Trust Network Analysis

**A graph-theoretic analysis pipeline for identifying high-trust entities and community structures in synthetic trust networks using PageRank centrality and greedy modularity community detection.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-3.1%2B-4B8BBE?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## Problem Statement

Trust is a foundational primitive in distributed systems — from organizational hierarchies and supply chain partnerships to federated identity networks and peer-to-peer recommendation systems. Understanding **who holds disproportionate trust** and **which clusters of entities form cohesive trust communities** is critical for:

- Identifying key influencers or single points of failure
- Understanding information flow and potential cascade paths
- Detecting tightly-coupled subsystems vulnerable to coordinated compromise
- Informing resource allocation and governance decisions

This project constructs a **synthetic trust network of 50 entities and 120 weighted relationships**, then applies two complementary analytical techniques:

1. **PageRank** — to quantify global trust centrality (which nodes are most trusted by the network as a whole)
2. **Greedy Modularity Community Detection** — to identify naturally forming clusters of highly interconnected entities

## Approach & Methodology

### Network Construction

A synthetic trust network is generated programmatically with the following properties:

| Property     | Value                                           |
| ------------ | ----------------------------------------------- |
| Nodes        | 50 (labeled Entity-00 through Entity-49)        |
| Edges        | 120 (undirected)                                |
| Edge weights | Trust scores ∈ [0, 1] drawn from U(0, 1)        |
| Connectivity | Guaranteed connected via spanning tree backbone |

The generation algorithm first builds a random spanning tree (ensuring full connectivity), then adds remaining edges randomly until the target of 120 edges is reached. Edge weights represent bilateral trust scores.

### PageRank Analysis

PageRank is computed with damping factor α = 0.85, using edge weights as transition probabilities. This produces a global ranking of node importance — nodes that are connected to many other well-connected, high-trust nodes receive higher scores.

**Top 5 Most Trusted Nodes:**

| Rank | Entity    | PageRank Score | Degree |
| ---- | --------- | -------------- | ------ |
| 1    | Entity-31 | 0.035417       | 7      |
| 2    | Entity-33 | 0.035392       | 9      |
| 3    | Entity-38 | 0.033212       | 7      |
| 4    | Entity-00 | 0.032605       | 8      |
| 5    | Entity-32 | 0.031663       | 7      |

> **Interpretation:** Entity-31 and Entity-33 emerge as the most trusted nodes despite differing degree counts (7 vs 9), indicating that PageRank captures trust propagation quality — not just connection quantity. Entity-33's higher degree doesn't translate to the top rank because the trust scores on Entity-31's edges carry more cumulative weight.

### Community Detection

Greedy modularity optimization partitions the network into communities by iteratively merging node pairs that maximize the modularity function Q — a measure of how much more internally connected each community is compared to a random equivalent.

**Detected Communities:**

| Community | Size | Internal Edges | Avg Trust Score |
| --------- | ---- | -------------- | --------------- |
| 0         | 10   | 14             | 0.5789          |
| 1         | 8    | 9              | 0.6810          |
| 2         | 7    | 7              | 0.4481          |
| 3         | 7    | 8              | 0.6949          |
| 4         | 6    | 7              | 0.5661          |
| 5         | 6    | 8              | 0.6774          |
| 6         | 6    | 5              | 0.6868          |

> **Interpretation:** The algorithm detected 7 communities ranging from 6 to 10 members. Community 3 has the highest average trust score (0.6949) despite being mid-sized, suggesting a highly cohesive subgroup. Community 2 has the lowest average trust (0.4481), indicating weaker internal bonds — a potential fragmentation point under stress.

## Tech Stack

| Component           | Technology                                         |
| ------------------- | -------------------------------------------------- |
| Language            | Python 3.10+                                       |
| Graph Analysis      | NetworkX (PageRank, greedy modularity communities) |
| Visualization       | matplotlib                                         |
| Numerical Computing | NumPy                                              |
| Data Source         | Synthetic (generated in-pipeline)                  |

## Project Structure

```
trust-network-analysis/
├── main.py                         # Entry point — runs full pipeline
├── requirements.txt                # Python dependencies
├── README.md
├── src/
│   ├── __init__.py
│   ├── generate_network.py         # Synthetic trust network generation
│   ├── analyze.py                  # PageRank & community detection
│   └── visualize.py                # Network graph & PageRank distribution plots
└── outputs/
    ├── trust_network.png           # Full network visualization (PageRank-sized, community-colored)
    └── pagerank_distribution.png   # PageRank score bar chart for all nodes
```

## How to Run

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Setup & Execution

```bash
# Clone the repository
git clone https://github.com/nischalaaa/trust-network-analysis.git
cd trust-network-analysis

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the pipeline
python main.py
```

All outputs are saved to the `outputs/` directory automatically.

## Sample Output

### Trust Network Visualization

The full network graph is rendered with:

- **Node size** proportional to PageRank score (larger nodes = more trusted)
- **Node color** indicating community membership (7 distinct communities)
- **Edge width** proportional to trust score (thicker edges = stronger trust)
- **Labels** shown only for the top-10 nodes to avoid visual clutter

![Trust Network](outputs/trust_network.png)

### PageRank Distribution

The bar chart ranks all 50 nodes by PageRank score in descending order. The top 5 nodes are highlighted in blue, revealing the trust distribution follows a moderately skewed pattern — a small set of entities holds disproportionate trust centrality.

![PageRank Distribution](outputs/pagerank_distribution.png)

---

## License

This project is released under the [MIT License](https://opensource.org/licenses/MIT).
