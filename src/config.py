"""Rutas, constantes y parámetros del pipeline."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "outputs"
FIG_DIR = OUT_DIR / "figures"
GRAPH_DIR = OUT_DIR / "graphs"
METRIC_DIR = OUT_DIR / "metrics"

for d in (DATA_DIR, FIG_DIR, GRAPH_DIR, METRIC_DIR):
    d.mkdir(parents=True, exist_ok=True)

KAGGLE_DATASET = "umeradnaan/daily-social-media-active-users"
RAW_CSV = DATA_DIR / "raw.csv"
CLEAN_CSV = DATA_DIR / "clean.csv"
FEATURES_CSV = DATA_DIR / "features.csv"

REFERENCE_DATE = "2026-05-15"

KNN_K = 15
TAU_TIME = 0.25
SEED = 42

SAMPLE_FOR_HEAVY_METRICS = 2000
