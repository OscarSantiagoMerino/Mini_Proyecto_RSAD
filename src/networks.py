"""Construcción de redes: simple (k-NN), bipartita usuario-plataforma y multicapa."""
from __future__ import annotations

from pathlib import Path
from typing import Dict

import networkx as nx
import numpy as np
import pandas as pd
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

from src.config import FEATURES_CSV, GRAPH_DIR, KNN_K, SEED, TAU_TIME


# --------------------------- helpers ---------------------------

def _gower_like_matrix(df: pd.DataFrame, cat_cols: list[str], num_cols: list[str]) -> np.ndarray:
    """Codificación mixta numérica + ordinal para k-NN. No es Gower exacta pero la aproxima
    asignando peso 1 a coincidencia categórica y distancia euclídea escalada en numéricas."""
    cat_codes = np.column_stack([
        pd.Categorical(df[c]).codes.astype(float) for c in cat_cols
    ])
    num = StandardScaler().fit_transform(df[num_cols].values)
    # Indicador one-hot reducido (códigos enteros, no se expanden a one-hot completo
    # para mantener memoria acotada; k-NN ya capta agrupamientos por código).
    return np.hstack([cat_codes, num])


# --------------------------- simple network ---------------------------

def build_simple_knn(df: pd.DataFrame, k: int = KNN_K) -> nx.Graph:
    cat = ["Platform", "Country", "Primary Usage"]
    num = ["Daily Time Spent", "account_age_days"]
    X = _gower_like_matrix(df, cat, num)

    nn = NearestNeighbors(n_neighbors=k + 1, algorithm="auto").fit(X)
    dists, idx = nn.kneighbors(X)

    G = nx.Graph()
    for i, row in df.iterrows():
        G.add_node(
            int(row["user_id"]),
            platform=row.get("Platform", ""),
            owner=row.get("Owner", ""),
            country=row.get("Country", ""),
            usage=row.get("Primary Usage", ""),
            tier=row.get("engagement_tier", ""),
            verified=bool(row.get("Verified Account", False)),
            time_spent=float(row.get("Daily Time Spent", 0)),
            age_days=int(row.get("account_age_days", 0)),
        )

    for i in range(len(df)):
        for jpos in range(1, k + 1):
            j = int(idx[i, jpos])
            d = float(dists[i, jpos])
            w = 1.0 / (1.0 + d)
            u, v = int(df.iloc[i]["user_id"]), int(df.iloc[j]["user_id"])
            if u == v:
                continue
            if G.has_edge(u, v):
                G[u][v]["weight"] = max(G[u][v]["weight"], w)
            else:
                G.add_edge(u, v, weight=w)

    print(f"[networks/simple_knn] nodes={G.number_of_nodes()}, edges={G.number_of_edges()}")
    return G


# --------------------------- bipartite network ---------------------------

def build_bipartite_user_platform(df: pd.DataFrame) -> nx.Graph:
    B = nx.Graph()
    for p in df["Platform"].unique():
        B.add_node(f"PLAT::{p}", bipartite="platform", label=p)
    for _, row in df.iterrows():
        u = int(row["user_id"])
        B.add_node(u, bipartite="user", country=row["Country"], tier=row["engagement_tier"])
        B.add_edge(u, f"PLAT::{row['Platform']}", weight=float(row["Daily Time Spent"]))
    print(f"[networks/bipartite] nodes={B.number_of_nodes()}, edges={B.number_of_edges()}")
    return B


def project_bipartite(B: nx.Graph, mode: str = "platform") -> nx.Graph:
    if mode == "platform":
        top = {n for n, d in B.nodes(data=True) if d.get("bipartite") == "platform"}
        return nx.bipartite.weighted_projected_graph(B, top)
    else:
        bot = {n for n, d in B.nodes(data=True) if d.get("bipartite") == "user"}
        return nx.bipartite.weighted_projected_graph(B, bot)


# --------------------------- multilayer network ---------------------------

def build_multilayer(df: pd.DataFrame, k: int = KNN_K, tau: float = TAU_TIME) -> Dict[str, nx.Graph]:
    """Devuelve un dict {layer_name: Graph}.

    L1: shared Platform (k-NN dentro de cada plataforma por tiempo+edad).
    L2: shared Country.
    L3: shared Primary Usage.
    L4: similitud por tiempo (|Δt| ≤ τ·σ_t), k-NN global por tiempo.
    """
    layers: Dict[str, nx.Graph] = {}
    num_cols = ["Daily Time Spent", "account_age_days"]
    X_num = StandardScaler().fit_transform(df[num_cols].values)

    def _category_layer(col: str, name: str) -> nx.Graph:
        G = nx.Graph()
        for cat_val, sub in df.groupby(col):
            if len(sub) < 2:
                continue
            sub_idx = sub.index.to_numpy()
            Xs = X_num[sub_idx]
            kk = min(k, len(sub_idx) - 1)
            nn = NearestNeighbors(n_neighbors=kk + 1).fit(Xs)
            _, idxs = nn.kneighbors(Xs)
            ids = sub["user_id"].to_numpy()
            for i in range(len(sub_idx)):
                u = int(ids[i])
                for jpos in range(1, kk + 1):
                    v = int(ids[idxs[i, jpos]])
                    if u != v:
                        G.add_edge(u, v, weight=1.0, layer=name)
        print(f"[multilayer/{name}] nodes={G.number_of_nodes()}, edges={G.number_of_edges()}")
        return G

    layers["L1_platform"] = _category_layer("Platform", "L1_platform")
    layers["L2_country"] = _category_layer("Country", "L2_country")
    layers["L3_usage"] = _category_layer("Primary Usage", "L3_usage")

    # L4: similitud temporal global, k-NN sobre el tiempo normalizado
    t_norm = X_num[:, [0]]
    sigma_t = float(np.std(t_norm))
    nn = NearestNeighbors(n_neighbors=k + 1).fit(t_norm)
    dists, idx = nn.kneighbors(t_norm)
    G4 = nx.Graph()
    ids = df["user_id"].to_numpy()
    for i in range(len(df)):
        for jpos in range(1, k + 1):
            d = float(dists[i, jpos])
            if d <= tau * sigma_t:
                u, v = int(ids[i]), int(ids[idx[i, jpos]])
                if u != v:
                    G4.add_edge(u, v, weight=1.0, layer="L4_time")
    layers["L4_time"] = G4
    print(f"[multilayer/L4_time] nodes={G4.number_of_nodes()}, edges={G4.number_of_edges()}")

    return layers


# --------------------------- persistencia ---------------------------

def save_gexf(G: nx.Graph, name: str) -> Path:
    p = GRAPH_DIR / f"{name}.gexf"
    nx.write_gexf(G, p)
    print(f"[networks] {name} → {p}")
    return p


def build_all(df: pd.DataFrame | None = None) -> Dict[str, nx.Graph]:
    if df is None:
        df = pd.read_csv(FEATURES_CSV)
    np.random.seed(SEED)

    G_simple = build_simple_knn(df)
    save_gexf(G_simple, "simple_knn")

    B = build_bipartite_user_platform(df)
    save_gexf(B, "bipartite_user_platform")
    P = project_bipartite(B, mode="platform")
    save_gexf(P, "bipartite_platform_projection")

    layers = build_multilayer(df)
    for name, L in layers.items():
        save_gexf(L, f"multilayer_{name}")

    return {"simple": G_simple, "bipartite": B, **{f"layer_{n}": L for n, L in layers.items()}}


if __name__ == "__main__":
    build_all()
