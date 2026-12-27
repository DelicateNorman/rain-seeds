"""Small finite cloud. Exact transition conventions, separate time and Laplace checks."""

from functools import lru_cache
from itertools import combinations
from flint import arb, ctx
import numpy as np
from scipy.linalg import expm
from histories import rate


def laplace(N, M, b, s, monomer_clock=False, double=False):
    # Explicit particles. Keep only the nonmonomer sizes until the first hit.
    @lru_cache(None)
    def rec(state):
        left = N + 2 * M - sum(state)
        assert left > 0
        norm = left if monomer_clock else N
        total = arb(0)
        weighted = arb(0)
        for i, x in enumerate(state):
            r = left * rate(x, 1) / norm
            total += r
            nxt = list(state)
            nxt[i] += 1
            weighted += r * (1 if x + 1 >= b else rec(tuple(sorted(nxt))))
        for i, j in combinations(range(len(state)), 2):
            x, y = state[i], state[j]
            if x == y:
                continue
            r = rate(x, y) * (2 if double else 1) / norm
            total += r
            nxt = [z for k, z in enumerate(state) if k != i and k != j] + [x + y]
            weighted += r * (1 if x + y >= b else rec(tuple(sorted(nxt))))
        return weighted / (s + total)

    return rec((2,) * M)


def matrix(N, M, b):
    # Size histogram includes monomers. Distinguish exact and overshoot arrivals.
    states = [(N, M) + (0,) * (b - 3)]
    numbers = {states[0]: 0}
    edges = []
    for j, counts in enumerate(states):
        assert sum((i + 1) * k for i, k in enumerate(counts)) == N + 2 * M
        for x in range(1, b):
            for y in range(1, x):
                m = counts[x - 1] * counts[y - 1]
                if not m:
                    continue
                u, v = np.cbrt(x), np.cbrt(y)
                r = m * (u + v) ** 3 * (u - v) / N
                if x + y >= b:
                    edges.append((j, -1 if x + y > b else -2, r))
                    continue
                nxt = list(counts)
                nxt[x - 1] -= 1
                nxt[y - 1] -= 1
                nxt[x + y - 1] += 1
                nxt = tuple(nxt)
                if nxt not in numbers:
                    numbers[nxt] = len(states)
                    states.append(nxt)
                edges.append((j, numbers[nxt], r))
    Q = np.zeros((len(states) + 2,) * 2)
    for j, k, r in edges:
        Q[j, k] += r
        Q[j, j] -= r
    assert max(abs(Q.sum(axis=1))) < 1.0e-10
    return Q


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    ctx.prec = 180
    for N, M, b in [(40, 3, 6), (50, 4, 8), (120, 4, 8)]:
        Q = matrix(N, M, b)
        left = Q[:-2, :-2]
        out = Q[:-2, -2:].sum(axis=1)
        f = 1 - 2 * b * M / N
        # The crude deterministic bound uses 2b per seed; here prior to the
        # first hit we can instead use b-1.
        f = max(f, 1 - (b - 1) * M / N)
        assert f > 0
        for s in [2, 5, 11]:
            a = laplace(N, M, b, s)
            u = laplace(N, M, b, s, monomer_clock=True)
            bad = laplace(N, M, b, s, double=True)
            alt = np.linalg.solve(s * np.eye(len(left)) - left, out)[0]
            assert abs(float(a) - alt) < 1.0e-11
            assert a < u and u < laplace(N, M, b, s * (N - (b - 1) * M) / arb(N))
            assert not bad.overlaps(a)
            print("cloud", N, M, b, len(left), s, a.str(15), u.str(15))
        point = expm(0.2 * Q)[0]
        assert abs(point.sum() - 1) < 1.0e-10 and min(point[-2:]) > 0
        print("at t=0.2: exact, overshoot, no hit", *point[-2:], point[:-2].sum())
    print(
        "nine generator matches, nine clock sandwiches and nine rate mutations checked"
    )
