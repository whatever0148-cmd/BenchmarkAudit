"""Experimental LP guided review count. No optimality guarantee."""
import numpy as np
from scipy.optimize import linprog
from audit import loss
from extra import q


def lp_progress(a, d, k, return_lp_lb=False):
    if k < 0 or int(k) != k or np.any(d <= 0):
        raise ValueError("Expected a nonnegative integer budget and positive margins")
    def answer(size, lower):
        return (size, lower) if return_lp_lb else size

    active = loss(a, k) >= d
    if not active.any():
        return answer(0, 0)
    a, d = a[:, active], d[active]
    if k == 1:
        size = int((a >= d).any(axis=1).sum())
        return answer(size, size)

    patterns, rem = np.unique(a, axis=0, return_counts=True)
    g = len(rem)
    lower = None
    while True:
        u = (patterns == 2).T @ rem
        v = (patterns == 1).T @ rem
        need = q(u, v, d, k)
        live = need > 0
        if not live.any():
            break
        # Only rivals with d > k can rely on the bound k + u.
        # A binary column needs only its individual covering inequality.
        switch = live & (v > 0) & (d > k)
        h = int(switch.sum())
        blocks, rhs = [], []

        def add(matrix, target, z=None):
            if z is None:
                z = np.zeros((len(target), h))
            blocks.append(np.hstack([matrix, z]))
            rhs.append(target)

        add((patterns[:, live] > 0).T, need[live])
        total = 2*u + v - d + 1
        forced = live & (v > 0) & (d <= k)
        if forced.any():
            add(patterns[:, forced].T, total[forced])
        if h:
            p = patterns[:, switch].T
            b = (u + k - d + 1)[switch]
            add(p == 2, b, np.diag(b))
            add(p, np.zeros(h), -np.diag(total[switch]))
        cap = np.r_[rem, np.ones(h)]
        res = linprog(np.r_[np.ones(g), np.zeros(h)],
                      A_ub=-np.vstack(blocks), b_ub=-np.concatenate(rhs),
                      bounds=np.column_stack([np.zeros_like(cap), cap]), method="highs")
        if not res.success:
            raise RuntimeError(res.message)
        if lower is None:
            lower = int(np.ceil(res.fun - 1e-8))
        x = res.x[:g]
        take = np.minimum(rem, np.floor(x + 1e-7).astype(int))
        if not take.any():
            g2 = need - q(np.maximum(0, u-1), v, d, k)
            g1 = need - q(u, np.maximum(0, v-1), d, k)
            gain = (patterns == 2) @ g2 + (patterns == 1) @ g1
            ratio = np.where(rem > 0, x / np.maximum(rem, 1), -1)
            take[np.lexsort((-np.arange(g), gain, ratio))[-1]] = 1
        # Even integral row counts can have fractional switch variables.
        # Recalculate the true demand on the residual after every commitment.
        rem -= take

    if np.any(loss(np.repeat(patterns, rem, axis=0), k) >= d):
        raise RuntimeError("Unsafe LP review plan")
    return answer(int(len(a) - rem.sum()), lower)
