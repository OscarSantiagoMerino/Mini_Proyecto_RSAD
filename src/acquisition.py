"""Descarga el dataset desde Kaggle y lo guarda como CSV crudo."""
from __future__ import annotations
import os
import shutil
from pathlib import Path

import pandas as pd

from src.config import KAGGLE_DATASET, RAW_CSV


def download_dataset() -> pd.DataFrame:
    try:
        import kagglehub
    except ImportError as e:
        raise SystemExit(
            "kagglehub no está instalado. Ejecutá: pip install -r requirements.txt"
        ) from e

    print(f"[acquisition] Descargando '{KAGGLE_DATASET}' …")
    path = Path(kagglehub.dataset_download(KAGGLE_DATASET))
    csvs = list(path.glob("*.csv"))
    if not csvs:
        raise FileNotFoundError(f"No se encontró un CSV en {path}")
    src = csvs[0]
    shutil.copy(src, RAW_CSV)
    print(f"[acquisition] Copia local en {RAW_CSV}")

    df = pd.read_csv(RAW_CSV)
    print(f"[acquisition] Filas={len(df)}, columnas={list(df.columns)}")
    return df


if __name__ == "__main__":
    download_dataset()
