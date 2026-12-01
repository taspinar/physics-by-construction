"""Shared helpers of the evaluability analysis of Issue 648 (read-only)."""

import gzip
import json
import math

import numpy as np


def sessions(path):
    """Yield the session records of a replay file (replay.py)."""
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        for line in handle:
            yield json.loads(line)


def scores(path):
    """Yield (session, score, fit or None) over every withheld score."""
    for s in sessions(path):
        for sc in s["scores"]:
            fit = s["fits"][sc["fit"]] if sc["fit"] is not None else None
            yield s, sc, fit


def kind_of(label):
    """The setting type from a score's label: 'sine', 'square', 'led'."""
    if label.startswith("square"):
        return "square"
    if label.startswith("sine"):
        return "sine"
    return "led"


def rho_total(j, info, se):
    """sqrt of the largest eigenvalue of M^-1/2 J C J' M^-1/2, C = info^-1,
    in floating point (via the eigendecomposition of info); inf when info
    is not positive definite in floating point."""
    w, v = np.linalg.eigh(np.asarray(info, float))
    if w.min() <= 0:
        return math.inf
    a = (np.asarray(j, float) / np.asarray(se, float)[:, None]) @ v / np.sqrt(w)
    return math.sqrt(max(np.linalg.eigvalsh(a @ a.T).max(), 0.0))


def lam_max(a):
    """sqrt of the largest eigenvalue of a a' (0 for an empty a)."""
    if a.shape[1] == 0:
        return 0.0
    return math.sqrt(max(float(np.linalg.eigvalsh(a @ a.T).max()), 0.0))
