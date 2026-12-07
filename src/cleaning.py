from pathlib import Path

import numpy as np
import pandas as pd


def load_data(path: str | Path) -> pd.DataFrame:
    """Read a Kaggle CSV or the documented scikit-learn WDBC snapshot."""
    path = Path(path)
    if path.name == "wdbc_sklearn.csv":
        features = [
            "radius", "texture", "perimeter", "area", "smoothness",
            "compactness", "concavity", "concave_points", "symmetry",
            "fractal_dimension"
        ]
        columns = [
            f"{feature}_{suffix}"
            for suffix in ["mean", "se", "worst"]
            for feature in features
        ]
        data = pd.read_csv(
            path,
            skiprows=1,
            header=None,
            names=columns + ["diagnosis"]
        )
        data["diagnosis"] = data["diagnosis"].map({0: "M", 1: "B"})
    else:
        data = pd.read_csv(path, dtype={"id": "string"})

    return data


def _require_columns(data: pd.DataFrame) -> None:
    """Raise a clear error when the input schema is incomplete."""
    required = {"diagnosis", "radius_mean", "texture_mean"}
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """Keep valid diagnosis/radius rows; mark invalid secondary texture as missing.

    Raw data are not mutated. No imputation or automatic duplicate removal.
    """
    _require_columns(data)
    clean = data.dropna(axis=1, how="all").copy()
    # Keep the secondary column even when all its measurements are missing.
    if "texture_mean" not in clean:
        clean["texture_mean"] = np.nan
    if "id" in data and "id" not in clean:
        clean["id"] = data["id"]
    if "radius_mean" not in clean or "diagnosis" not in clean:
        raise ValueError("Primary analysis columns are entirely missing.")
    clean["diagnosis"] = clean["diagnosis"].map({
        "M": "Malignant", "B": "Benign", "Malignant": "Malignant", "Benign": "Benign"
    })
    for column in ["radius_mean", "texture_mean"]:
        values = pd.to_numeric(clean[column], errors="coerce")
        clean[column] = values.where(np.isfinite(values) & (values > 0))
    return clean.loc[clean["diagnosis"].notna() & clean["radius_mean"].notna()].reset_index(drop=True)


def validate_data(data: pd.DataFrame) -> dict[str, bool]:
    """Check primary analysis integrity; allow missing secondary texture."""
    _require_columns(data)
    radius = data["radius_mean"]
    texture = data["texture_mean"].dropna()
    checks = {
        "required_columns_present": True,
        "no_missing_primary_values": data[["diagnosis", "radius_mean"]].notna().all().all(),
        "both_diagnoses_present": set(data["diagnosis"]) == {"Benign", "Malignant"},
        "positive_finite_radius": np.isfinite(radius).all() and (radius > 0).all(),
        "valid_observed_texture": np.isfinite(texture).all() and (texture > 0).all(),
        "each_group_has_two_or_more": (data["diagnosis"].value_counts() >= 2).all(),
    }
    if "id" in data.columns:
        checks["ids_complete_and_unique"] = data["id"].notna().all() and data["id"].is_unique
    return {key: bool(value) for key, value in checks.items()}
