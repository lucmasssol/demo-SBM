"""
Stochastic Block Model (SBM) graph generator using NetworkX.

The stochastic block model partitions nodes into communities (blocks).
Edges are drawn independently with probabilities that depend on the
community membership of the two endpoints.
"""

import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


def generate_sbm(sizes, probs, seed=42):
    """Generate a Stochastic Block Model graph.

    Parameters
    ----------
    sizes : list of int
        Number of nodes in each block/community.
    probs : list of list of float
        Square matrix of edge probabilities between blocks.
        probs[i][j] is the probability of an edge between a node in block i
        and a node in block j.
    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    G : networkx.Graph
        The generated SBM graph with a 'block' node attribute indicating
        each node's community.
    """
    G = nx.stochastic_block_model(sizes, probs, seed=seed)
    return G


def print_stats(G, sizes):
    """Print basic statistics of the graph."""
    n_blocks = len(sizes)
    print(f"Nodes        : {G.number_of_nodes()}")
    print(f"Edges        : {G.number_of_edges()}")
    print(f"Communities  : {n_blocks} (sizes: {sizes})")
    print(f"Density      : {nx.density(G):.4f}")

    for i in range(n_blocks):
        block_nodes = [n for n, d in G.nodes(data=True) if d.get("block") == i]
        intra_edges = G.subgraph(block_nodes).number_of_edges()
        print(f"  Block {i}: {len(block_nodes)} nodes, {intra_edges} intra-community edges")


def visualize(G, sizes, output_file="sbm_graph.png"):
    """Draw the graph, coloring nodes by community."""
    colors = plt.cm.tab10.colors
    node_color = [colors[G.nodes[n]["block"] % len(colors)] for n in G.nodes()]

    pos = nx.spring_layout(G, seed=42)

    fig, ax = plt.subplots(figsize=(8, 6))
    nx.draw_networkx(
        G,
        pos=pos,
        node_color=node_color,
        node_size=80,
        with_labels=False,
        edge_color="#cccccc",
        width=0.5,
        ax=ax,
    )

    patches = [
        mpatches.Patch(color=colors[i % len(colors)], label=f"Block {i} ({sizes[i]} nodes)")
        for i in range(len(sizes))
    ]
    ax.legend(handles=patches, loc="upper left", fontsize=8)
    ax.set_title("Stochastic Block Model Graph")
    ax.axis("off")

    fig.tight_layout()
    fig.savefig(output_file, dpi=150)
    print(f"Graph visualisation saved to '{output_file}'")
    plt.close(fig)


def main():
    # --- Configuration ---------------------------------------------------
    # Block sizes: three communities of 30, 20, and 25 nodes
    sizes = [30, 20, 25]

    # Edge probability matrix:
    #   High probability (0.6) within the same community
    #   Low probability  (0.05) between different communities
    probs = [
        [0.6,  0.05, 0.05],
        [0.05, 0.6,  0.05],
        [0.05, 0.05, 0.6 ],
    ]
    # ---------------------------------------------------------------------

    print("Generating Stochastic Block Model graph ...")
    G = generate_sbm(sizes, probs, seed=42)

    print_stats(G, sizes)
    visualize(G, sizes)


if __name__ == "__main__":
    main()
