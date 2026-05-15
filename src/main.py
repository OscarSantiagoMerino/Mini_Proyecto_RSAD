"""Orquestador del pipeline completo."""
from __future__ import annotations

from src import acquisition, cleaning, features, networks, metrics, communities, visualization


def main() -> None:
    print("=" * 60)
    print("Mini Proyecto RSAD — pipeline completo")
    print("=" * 60)

    df_raw = acquisition.download_dataset()
    df_clean = cleaning.clean(df_raw)
    df_feat = features.build_features(df_clean)

    graphs = networks.build_all(df_feat)

    # Para análisis pesado, descartamos la bipartita cruda (grado dominado por nodos-plataforma)
    analysis_graphs = {k: v for k, v in graphs.items() if k != "bipartite"}

    metrics.run(analysis_graphs)
    communities.run(analysis_graphs)
    visualization.run(analysis_graphs)

    print("\n[main] Pipeline finalizado. Revisá outputs/ para resultados.")


if __name__ == "__main__":
    main()
