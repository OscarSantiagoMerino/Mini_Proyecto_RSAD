"""Limpieza y normalización del dataset crudo."""
from __future__ import annotations

import numpy as np
import pandas as pd

from src.config import CLEAN_CSV, RAW_CSV


CANONICAL = {
    "platform": "Platform",
    "owner": "Owner",
    "primary usage": "Primary Usage",
    "primary_usage": "Primary Usage",
    "country": "Country",
    "daily time spent (min)": "Daily Time Spent",
    "daily_time_spent": "Daily Time Spent",
    "daily time spent": "Daily Time Spent",
    "verified account": "Verified Account",
    "verified_account": "Verified Account",
    "date joined": "Date Joined",
    "date_joined": "Date Joined",
}


def _rename(df: pd.DataFrame) -> pd.DataFrame:
    new = {c: CANONICAL.get(c.strip().lower(), c) for c in df.columns}
    return df.rename(columns=new)


def clean(df: pd.DataFrame | None = None) -> pd.DataFrame:
    if df is None:
        df = pd.read_csv(RAW_CSV)
    df = _rename(df)

    # Duplicados exactos
    before = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    print(f"[cleaning] Duplicados eliminados: {before - len(df)}")

    # Tipos
    if "Daily Time Spent" in df.columns:
        df["Daily Time Spent"] = pd.to_numeric(df["Daily Time Spent"], errors="coerce")
        med = df["Daily Time Spent"].median()
        df["Daily Time Spent"] = df["Daily Time Spent"].fillna(med)

    if "Verified Account" in df.columns:
        df["Verified Account"] = df["Verified Account"].astype(str).str.strip().str.lower()
        df["Verified Account"] = df["Verified Account"].map(
            {"true": True, "false": False, "yes": True, "no": False, "1": True, "0": False}
        ).fillna(False)

    if "Date Joined" in df.columns:
        df["Date Joined"] = pd.to_datetime(df["Date Joined"], errors="coerce")
        df = df.dropna(subset=["Date Joined"]).reset_index(drop=True)

    # Imputación moda en categóricas
    for col in ("Platform", "Owner", "Primary Usage", "Country"):
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
            mode = df[col].mode(dropna=True)
            if not mode.empty:
                df[col] = df[col].replace({"": mode.iloc[0], "nan": mode.iloc[0]})

    # Outlier flag (IQR ×3)
    if "Daily Time Spent" in df.columns:
        q1, q3 = df["Daily Time Spent"].quantile([0.25, 0.75])
        iqr = q3 - q1
        lo, hi = q1 - 3 * iqr, q3 + 3 * iqr
        df["is_outlier"] = ((df["Daily Time Spent"] < lo) | (df["Daily Time Spent"] > hi)).astype(int)

    df["user_id"] = np.arange(len(df))
    df.to_csv(CLEAN_CSV, index=False)
    print(f"[cleaning] Guardado en {CLEAN_CSV} ({len(df)} filas)")
    return df


if __name__ == "__main__":
    clean()
