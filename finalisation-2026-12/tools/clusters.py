"""Cluster countries on maturity × driver profile, with stability across Monte Carlo draws."""
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import squareform


def features(mat, profile):
    """mat: [countries]; profile: {driver: [countries]} -> feature matrix.

    Maturity is z-scored; the profile block is scaled so its total variance equals 1,
    so the two axes weigh the same.
    """
    m = (mat - mat.mean()) / (mat.std() + 1e-9)
    P = np.stack([profile[d] for d in sorted(profile)], axis=1)
    P = P - P.mean(axis=0)
    tv = P.var(axis=0).sum()
    P = P / np.sqrt(tv + 1e-9)
    return np.column_stack([m, P])


def ward(X, k):
    return fcluster(linkage(X, method="ward"), k, criterion="maxclust") - 1


def align(labels, ref, k):
    """Relabel `labels` to best match `ref` (Hungarian on the contingency table)."""
    C = np.zeros((k, k))
    for a, b in zip(labels, ref):
        C[a, b] += 1
    r, c = linear_sum_assignment(-C)
    m = dict(zip(r, c))
    return np.array([m.get(x, x) for x in labels])


def stability(feature_draws, k, ref_labels):
    """feature_draws: iterable of [countries, f] -> membership probs, co-assignment."""
    n_c = len(ref_labels)
    memb = np.zeros((n_c, k))
    co = np.zeros((n_c, n_c))
    t = 0
    for X in feature_draws:
        lab = align(ward(X, k), ref_labels, k)
        memb[np.arange(n_c), lab] += 1
        co += (lab[:, None] == lab[None, :])
        t += 1
    return memb / t, co / t


def consensus(co, k):
    """Final clusters from the co-assignment matrix (average linkage on 1 - co)."""
    d = 1.0 - co
    np.fill_diagonal(d, 0.0)
    return fcluster(linkage(squareform(d, checks=False), method="average"), k,
                    criterion="maxclust") - 1


def silhouette(X, labels):
    from sklearn.metrics import silhouette_score
    if len(set(labels)) < 2:
        return float("nan")
    return float(silhouette_score(X, labels))
