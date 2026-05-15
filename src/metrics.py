"""Cálculo de métricas estructurales de SNA."""
from __future__ import annotations

from typing import Dict

import networkx as nx
import pandas as pd

from src.config import GRAPH_DIR, METRIC_DIR, SAMPLE_FOR_HEAVY_METRICS, SEED


def _maybe_subsample(G: nx.Graph, max_nodes: int = SAMPLE_FOR_HEAVY_METRICS) -> nx.Graph:
    if G.number_of_nodes() <= max_nodes:
        return G
    import random
    random.seed(SEED)
    keep = set(random.sample(list(G.nodes()), max_nodes))
    return G.subgraph(keep).copy()


def compute_centralities(G: nx.Graph) -> pd.DataFrame:
    print(f"[metrics] grafo n={G.number_of_nodes()} m={G.number_of_edges()}")
    degree = nx.degree_centrality(G)

    # betweenness y closeness son O(n^3) — submuestreamos para grafos grandes
    Gs = _maybe_subsample(G)
    print(f"[metrics] (sub)muestra para betweenness/closeness: n={Gs.number_of_nodes()}")
    between = nx.betweenness_centrality(Gs, k=min(500, Gs.number_of_nodes()), seed=SEED)
    close = nx.closeness_centrality(Gs)
    try:
        eigen = nx.eigenvector_centrality_numpy(G, max_iter=1000)
    except Exception:
        eigen = {n: 0.0 for n in G.nodes()}

    rows = []
    for n in G.nodes():
        rows.append({
            "node": n,
            "degree_centrality": degree.get(n, 0.0),
            "betweenness_centrality": between.get(n, float("nan")),
            "closeness_centrality": close.get(n, float("nan")),
            "eigenvector_centrality": eigen.get(n, 0.0),
        })
    return pd.DataFrame(rows)


def compute_summary(G: nx.Graph, name: str) -> dict:
    summary = {
        "name": name,
        "nodes": G.number_of_nodes(),
        "edges": G.number_of_edges(),
        "density": nx.density(G),
        "avg_clustering": nx.average_clustering(G) if G.number_of_edges() > 0 else 0.0,
        "n_connected_components": nx.number_connected_components(G),
        "largest_cc_size": len(max(nx.connected_components(G), key=len)) if G.number_of_nodes() else 0,
    }
    return summary


def run(graphs: Dict[str, nx.Graph]) -> pd.DataFrame:
    summaries = []
    for name, G in graphs.items():
        if G.number_of_edges() == 0:
            print(f"[metrics] {name}: sin aristas, saltando")
            continue
        s = compute_summary(G, name)
        summaries.append(s)

        cents = compute_centralities(G)
        cents.to_csv(METRIC_DIR / f"centralities_{name}.csv", index=False)
        print(f"[metrics] centralidades guardadas: centralities_{name}.csv")

    df_sum = pd.DataFrame(summaries)
    df_sum.to_csv(METRIC_DIR / "summary.csv", index=False)
    print(f"[metrics] resumen → {METRIC_DIR / 'summary.csv'}")
    return df_sum


def load_graphs() -> Dict[str, nx.Graph]:
    import networkx as nx
    out = {}
    for p in GRAPH_DIR.glob("*.gexf"):
        out[p.stem] = nx.read_gexf(p)
    return out


if __name__ == "__main__":
    run(load_graphs())
