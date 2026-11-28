import numpy as np
import pandas as pd


def load_data(path):
    """Read a Kaggle CSV or the documented scikit-learn WDBC snapshot."""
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


def clean_data(data):
    """Return a cleaned copy without changing the original DataFrame."""
    clean = data.dropna(axis=1, how="all").copy()
    clean["diagnosis"] = clean["diagnosis"].map({
        "M": "Malignant", "B": "Benign"
    })

    for column in ["radius_mean", "texture_mean"]:
        clean[column] = pd.to_numeric(
            clean[column], errors="coerce"
        )

    clean = clean.loc[
        clean["diagnosis"].notna() &
        np.isfinite(clean["radius_mean"]) &
        np.isfinite(clean["texture_mean"]) &
        (clean["radius_mean"] > 0) &
        (clean["texture_mean"] > 0)
    ].copy()

    return clean.reset_index(drop=True)


def validate_data(data):
    """Check the assumptions needed for the analysis."""
    required = ["diagnosis", "radius_mean", "texture_mean"]
    assert all(column in data.columns for column in required)
    measurements = data[["radius_mean", "texture_mean"]]
    checks = {
        "required_columns_present": True,
        "no_missing_analysis_values": data[required].notna().all().all(),
        "both_diagnoses_present": set(data["diagnosis"]) == {"Benign", "Malignant"},
        "positive_finite_measurements": (
            np.isfinite(measurements).all().all() and
            (measurements > 0).all().all()
        ),
        "each_group_has_two_or_more": (data["diagnosis"].value_counts() >= 2).all()
    }
    if "id" in data.columns:
        checks["ids_complete_and_unique"] = (
            data["id"].notna().all() and data["id"].is_unique
        )

    return checks
