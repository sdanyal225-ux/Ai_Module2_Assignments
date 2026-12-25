"""Assignment B1 (optional practice): NumPy drills.

Twelve short functions. No `for`/`while` loops or comprehensions: the autograder checks.
    uv run pytest -v
"""

import numpy as np


def evens(n: int) -> np.ndarray:
    """The even numbers from 0 up to and including n. Hint: np.arange with a step."""
    return np.arange(0, n + 1, 2)


def reverse(a: np.ndarray) -> np.ndarray:
    """The array in reverse order (slicing)."""
    return a[::-1]


def checkerboard(n: int) -> np.ndarray:
    """An n x n array of 0s and 1s, with 1 where (row + column) is odd.

    Hint: np.indices((n, n)).sum(axis=0) % 2
    """
    return np.indices((n, n)).sum(axis=0) % 2


def replace_negatives(a: np.ndarray) -> np.ndarray:
    """A copy with every negative value replaced by 0. Hint: np.where."""
    return np.where(a < 0, 0, a)


def row_max_positions(m: np.ndarray) -> np.ndarray:
    """For each row of a 2D array, the column index of its largest value."""
    return np.argmax(m, axis=1)


def percent_of_row_total(m: np.ndarray) -> np.ndarray:
    """Each value as a percentage of its row's total, rounded to 1 decimal (broadcasting with keepdims)."""
    row_totals = m.sum(axis=1, keepdims=True)
    return np.round((m / row_totals) * 100, 1)



def distance_matrix(points: np.ndarray) -> np.ndarray:
    """Euclidean distance between every pair of 2D points: an (n, n) array.

    Hint: diff = points[:, None, :] - points[None, :, :]; then sqrt of the sum of squares on the last axis.
    """
    diff = points[:, None, :] - points[None, :, :]
    return np.sqrt(np.sum(diff ** 2, axis=-1))

def clip_outliers(a: np.ndarray, k: float = 2.0) -> np.ndarray:
    """Clip values to the range mean +/- k standard deviations. Hint: np.clip."""
    mean = np.mean(a)
    std = np.std(a)
    return np.clip(a, mean - k * std, mean + k * std)


def count_in_ranges(a: np.ndarray, edges: list[float]) -> np.ndarray:
    """How many values fall in each range between consecutive edges. Hint: np.histogram(a, bins=edges)[0]."""
    return np.histogram(a, bins=edges)[0]

def cosine_similarity(u: np.ndarray, v: np.ndarray) -> float:
    """u . v / (|u| |v|), rounded to 4. You'll use this for embeddings in Module 7."""
    similarity = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))
    return round(float(similarity), 4)


def softmax(z: np.ndarray) -> np.ndarray:
    """exp(z - max(z)) / sum(exp(z - max(z))). Subtracting the max avoids overflow. Sums to 1."""
    exp_values = np.exp(z - np.max(z))
    return exp_values / np.sum(exp_values)



def moving_sum(a: np.ndarray, window: int) -> np.ndarray:
    """Sum of each run of `window` consecutive values. Hint: cumulative sums, or np.convolve."""
    cumulative = np.cumsum(a)
    cumulative = np.insert(cumulative, 0, 0)
    return cumulative[window:] - cumulative[:-window] 