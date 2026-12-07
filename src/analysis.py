"""Reusable descriptive statistics and independent two-sample bootstrap."""
import numpy as np
import pandas as pd


def _sample(values: np.ndarray) -> np.ndarray:
    """Validate a finite, one-dimensional numerical sample."""
    values = np.asarray(values, dtype=float)
    if values.ndim != 1 or values.size < 2 or not np.isfinite(values).all():
        raise ValueError("Each sample must contain at least two finite values in one dimension.")
    return values


def summarize_group(data: pd.DataFrame, group_col: str, value_col: str) -> pd.DataFrame:
    """Return counts, means, sample SDs, medians and ranges by group.

    Missing values of value_col are excluded from its summary.
    """
    return (data.groupby(group_col)[value_col]
            .agg(["count", "mean", "std", "median", "min", "max"])
            .reset_index())


def difference_in_means(x: np.ndarray, y: np.ndarray) -> float:
    """Return mean(x) minus mean(y) for two finite samples."""
    return float(_sample(x).mean() - _sample(y).mean())


def bootstrap_difference(x: np.ndarray, y: np.ndarray, n_boot: int,
                         rng: np.random.Generator) -> np.ndarray:
    """Return n_boot mean differences from independent within-group resamples.

    x and y are finite one-dimensional arrays with at least two observations.
    n_boot is an integer >= 2; rng is a caller-supplied NumPy generator.
    Each replicate preserves the original group sizes and samples with replacement.
    """
    x, y = _sample(x), _sample(y)
    if isinstance(n_boot, (bool, np.bool_)) or not isinstance(n_boot, (int, np.integer)) or n_boot < 2:
        raise ValueError("n_boot must be an integer of at least two.")
    results = np.empty(n_boot)
    for b in range(n_boot):
        x_sample = rng.choice(x, size=x.size, replace=True)
        y_sample = rng.choice(y, size=y.size, replace=True)
        results[b] = x_sample.mean() - y_sample.mean()
    return results


def bootstrap_summary(estimates: np.ndarray, confidence: float = 0.95) -> dict[str, float]:
    """Return sample SD and equal-tailed percentile limits of bootstrap replicates."""
    estimates = _sample(estimates)
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between zero and one.")
    alpha = (1 - confidence) / 2
    lower, upper = np.quantile(estimates, [alpha, 1 - alpha])
    return {"bootstrap_se": float(estimates.std(ddof=1)),
            "lower_ci": float(lower), "upper_ci": float(upper)}


def independent_mean_se(x: np.ndarray, y: np.ndarray) -> float:
    """Estimate the independent-means standard error without equal-variance assumptions."""
    x, y = _sample(x), _sample(y)
    return float(np.sqrt(x.var(ddof=1) / x.size + y.var(ddof=1) / y.size))
