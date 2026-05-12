# demo-SBM

A minimal Python demo that generates and visualises a **Stochastic Block Model (SBM)** graph using [NetworkX](https://networkx.org/).

## What is a Stochastic Block Model?

An SBM partitions nodes into *communities* (blocks). Edges are drawn independently, with probabilities that depend solely on the community membership of the two endpoints. This makes it a popular benchmark for community-detection algorithms.

## Files

| File | Description |
|------|-------------|
| `sbm.py` | Main script — generates the SBM graph and saves a visualisation |
| `requirements.txt` | Python dependencies |

## Quick start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the demo
python sbm.py
```

The script will print graph statistics and write a `sbm_graph.png` visualisation to the current directory.

## Configuration

Edit the `main()` function in `sbm.py` to adjust:

* **`sizes`** — list of community sizes, e.g. `[30, 20, 25]`
* **`probs`** — square matrix of edge probabilities between blocks

```python
sizes = [30, 20, 25]

probs = [
    [0.6,  0.05, 0.05],   # high within-community probability
    [0.05, 0.6,  0.05],
    [0.05, 0.05, 0.6 ],   # low between-community probability
]
```

## Example output

```
Generating Stochastic Block Model graph ...
Nodes        : 75
Edges        : 625
Communities  : 3 (sizes: [30, 20, 25])
Density      : 0.2252
  Block 0: 30 nodes, 259 intra-community edges
  Block 1: 20 nodes, 109 intra-community edges
  Block 2: 25 nodes, 166 intra-community edges
Graph visualisation saved to 'sbm_graph.png'
```
