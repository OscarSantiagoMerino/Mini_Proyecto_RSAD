"""Detección de comunidades con Louvain y (opcionalmente) Leiden."""
from __future__ import annotations

from typing import Dict

import networkx as nx
import pandas as pd

from src.config import METRIC_DIR, SEED


def louvain_partition(G: nx.Graph) -> dict:
    try:
        import community as community_louvain  # python-louvain
    except ImportError:
        raise SystemExit("Instalá python-louvain: pip install python-louvain")
    return community_louvain.best_partition(G, weight="weight", random_state=SEED)


def leiden_partition(G: nx.Graph) -> dict | None:
    try:
        import igraph as ig
        import leidenalg as la
    except ImportError:
        print("[communities] leidenalg/igraph no disponibles; se omite Leiden")
        return None

    mapping = {n: i for i, n in enumerate(G.nodes())}
    inv = {i: n for n, i in mapping.items()}
    edges = [(mapping[u], mapping[v]) for u, v in G.edges()]
    weights = [G[u][v].get("weight", 1.0) for u, v in G.edges()]
    g_ig = ig.Graph(n=len(mapping), edges=edges, directed=False)
    g_ig.es["weight"] = weights
    part = la.find_partition(g_ig, la.RBConfigurationVertexPartition, weights="weight", seed=SEED)
    return {inv[i]: c for i, c in enumerate(part.membership)}


def evaluate(G: nx.Graph, partition: dict) -> dict:
    try:
        import community as community_louvain
        mod = community_louvain.modularity(partition, G, weight="weight")
    except Exception:
        mod = float("nan")
    n_comm = len(set(partition.values()))
    return {"modularity": mod, "n_communities": n_comm}


def run(graphs: Dict[str, nx.Graph]) -> pd.DataFrame:
    rows = []
    for name, G in graphs.items():
        if G.number_of_edges() == 0:
            continue
        print(f"[communities] {name} — Louvain …")
        louv = louvain_partition(G)
        ev_l = evaluate(G, louv)
        ev_l.update({"graph": name, "algorithm": "louvain"})
        rows.append(ev_l)

        # Persistir membresía
        pd.DataFrame(
            [{"node": n, "community": c} for n, c in louv.items()]
        ).to_csv(METRIC_DIR / f"communities_{name}_louvain.csv", index=False)

        leid = leiden_partition(G)
        if leid is not None:
            ev_li = evaluate(G, leid)
            ev_li.update({"graph": name, "algorithm": "leiden"})
            rows.append(ev_li)
            pd.DataFrame(
                [{"node": n, "community": c} for n, c in leid.items()]
            ).to_csv(METRIC_DIR / f"communities_{name}_leiden.csv", index=False)

    df = pd.DataFrame(rows)
    df.to_csv(METRIC_DIR / "communities_summary.csv", index=False)
    print(f"[communities] resumen → {METRIC_DIR / 'communities_summary.csv'}")
    return df


if __name__ == "__main__":
    from src.metrics import load_graphs
    run(load_graphs())
