import numpy as np


def summarize_group(data, group_col, value_col):
    """Return descriptive statistics for each group."""
    summary = (
        data.groupby(group_col)[value_col]
        .agg(["count", "mean", "std", "median", "min", "max"])
        .reset_index()
    )

    return summary


def difference_in_means(x, y):
    """Return the mean of x minus the mean of y."""
    return x.mean() - y.mean()


def bootstrap_difference(x, y, n_boot, rng):
    """Resample each group separately and return mean differences."""
    if len(x) < 2 or len(y) < 2 or n_boot < 2:
        raise ValueError("Both groups and the bootstrap require at least two values.")

    results = np.empty(n_boot)

    for b in range(n_boot):
        x_sample = rng.choice(
            x,
            size=len(x),
            replace=True
        )
        y_sample = rng.choice(
            y,
            size=len(y),
            replace=True
        )
        results[b] = difference_in_means(
            x_sample,
            y_sample
        )

    return results
