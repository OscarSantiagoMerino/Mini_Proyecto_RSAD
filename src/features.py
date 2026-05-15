"""Ingeniería de variables derivadas para el análisis de red."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from src.config import CLEAN_CSV, FEATURES_CSV, REFERENCE_DATE, SEED


CONTINENT_MAP_HINT = {
    "United States": "North America", "Canada": "North America", "Mexico": "North America",
    "Brazil": "South America", "Argentina": "South America", "Chile": "South America", "Colombia": "South America",
    "United Kingdom": "Europe", "Germany": "Europe", "France": "Europe", "Spain": "Europe", "Italy": "Europe",
    "Russia": "Europe", "Netherlands": "Europe", "Sweden": "Europe", "Poland": "Europe",
    "China": "Asia", "Japan": "Asia", "South Korea": "Asia", "India": "Asia", "Indonesia": "Asia",
    "Philippines": "Asia", "Vietnam": "Asia", "Thailand": "Asia", "Pakistan": "Asia", "Bangladesh": "Asia",
    "Nigeria": "Africa", "South Africa": "Africa", "Egypt": "Africa", "Kenya": "Africa",
    "Australia": "Oceania", "New Zealand": "Oceania",
    "Saudi Arabia": "Middle East", "Turkey": "Middle East", "Israel": "Middle East", "UAE": "Middle East",
}


def build_features(df: pd.DataFrame | None = None) -> pd.DataFrame:
    if df is None:
        df = pd.read_csv(CLEAN_CSV, parse_dates=["Date Joined"])

    ref = pd.to_datetime(REFERENCE_DATE)
    df["account_age_days"] = (ref - df["Date Joined"]).dt.days.clip(lower=0)

    # Engagement tier por quintiles
    df["engagement_tier"] = pd.qcut(
        df["Daily Time Spent"], q=5,
        labels=["Low", "Mid-Low", "Mid", "Mid-High", "High"],
        duplicates="drop",
    ).astype(str)

    # Behavioral profile con K-Means(5)
    feats = StandardScaler().fit_transform(df[["Daily Time Spent", "account_age_days"]])
    km = KMeans(n_clusters=5, random_state=SEED, n_init=10)
    df["behavioral_profile"] = km.fit_predict(feats)

    # Cluster continental
    df["country_cluster"] = df["Country"].map(CONTINENT_MAP_HINT).fillna("Other")

    # Flags por owner
    for owner in df["Owner"].dropna().unique():
        flag = f"is_{owner.lower().replace(' ', '_')}_owner"
        df[flag] = (df["Owner"] == owner).astype(int)

    df.to_csv(FEATURES_CSV, index=False)
    print(f"[features] {len(df)} filas guardadas en {FEATURES_CSV}")
    print(f"[features] Columnas finales: {list(df.columns)}")
    return df


if __name__ == "__main__":
    build_features()
