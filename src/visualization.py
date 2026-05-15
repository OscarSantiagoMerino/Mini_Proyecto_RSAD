"""Visualización diagnóstica de los grafos."""
from __future__ import annotations

from typing import Dict

import matplotlib.pyplot as plt
import networkx as nx

from src.config import FIG_DIR, SEED


def draw_graph(G: nx.Graph, name: str, max_nodes: int = 1500) -> None:
    if G.number_of_nodes() == 0:
        return
    H = G
    if G.number_of_nodes() > max_nodes:
        import random
        random.seed(SEED)
        keep = set(random.sample(list(G.nodes()), max_nodes))
        H = G.subgraph(keep).copy()

    plt.figure(figsize=(11, 9))
    pos = nx.spring_layout(H, seed=SEED, k=0.15, iterations=30)
    degrees = dict(H.degree())
    sizes = [10 + 2 * degrees[n] for n in H.nodes()]
    nx.draw_networkx_nodes(H, pos, node_size=sizes, alpha=0.7)
    nx.draw_networkx_edges(H, pos, alpha=0.15, width=0.4)
    plt.title(f"{name}  (n={H.number_of_nodes()}, m={H.number_of_edges()})")
    plt.axis("off")
    out = FIG_DIR / f"{name}.png"
    plt.tight_layout()
    plt.savefig(out, dpi=140)
    plt.close()
    print(f"[viz] {name} → {out}")


def degree_histogram(G: nx.Graph, name: str) -> None:
    if G.number_of_nodes() == 0:
        return
    degs = [d for _, d in G.degree()]
    plt.figure(figsize=(7, 5))
    plt.hist(degs, bins=40, edgecolor="black", alpha=0.8)
    plt.xlabel("Grado")
    plt.ylabel("Frecuencia")
    plt.title(f"Distribución de grados — {name}")
    out = FIG_DIR / f"degree_hist_{name}.png"
    plt.tight_layout()
    plt.savefig(out, dpi=140)
    plt.close()
    print(f"[viz] hist {name} → {out}")


def run(graphs: Dict[str, nx.Graph]) -> None:
    for name, G in graphs.items():
        draw_graph(G, name)
        degree_histogram(G, name)


if __name__ == "__main__":
    from src.metrics import load_graphs
    run(load_graphs())
