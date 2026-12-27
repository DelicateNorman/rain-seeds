"""Independent ordered collision histories and finite coefficient checks."""

from math import factorial
from collections import defaultdict
from functools import cache
from itertools import combinations
from flint import ctx, arb


@cache
def rate(i, j):
    if i == j:
        return arb(0)
    u, v = arb(i).root(3), arb(j).root(3)
    return (u + v) ** 2 * abs(u * u - v * v)


def ordered(r, n, mutant=False):
    # Each indexed position is an available droplet, even if sizes coincide.
    # No time integration: the integrated gain coefficients count time orders.
    box = {(2,) * r: arb(1) / factorial(r)}
    levels = {}
    for _ in range(n - r):
        new = defaultdict(arb)
        for sizes, wt in box.items():
            if len(sizes) == 1:
                levels[sizes[0]] = wt
            if sum(sizes) < n:
                for i, size in enumerate(sizes):
                    nxt = list(sizes)
                    nxt[i] += 1
                    new[tuple(sorted(nxt))] += wt * rate(size, 1)
            for i, j in combinations(range(len(sizes)), 2):
                a, b = sizes[i], sizes[j]
                if a == b:
                    continue
                nxt = [v for h, v in enumerate(sizes) if h != i and h != j] + [a + b]
                new[tuple(sorted(nxt))] += wt * rate(a, b) * (2 if mutant else 1)
        box = new
    return levels


def gains(n):
    # Ordinary polynomial powers in elapsed time, not factorial-scaled.
    out = [{} for _ in range(n + 1)]
    out[2] = {1: arb(1)}
    for j in range(3, n + 1):
        z = defaultdict(arb)
        for r, c in out[j - 1].items():
            z[r] += rate(j - 1, 1) * c
        for h in range(2, j - 1):
            for a, c in out[h].items():
                for b, d in out[j - h].items():
                    if a + b <= 6:
                        z[a + b] += rate(h, j - h) * c * d / 2
        out[j] = {r: c / (j - r - 1) for r, c in z.items() if not c.is_zero()}
    return out


def main():
    from coefficients import table

    n = 250
    ctx.prec = 160
    c = gains(n)
    boxes = [ordered(r, 18) for r in range(1, 7)]
    approx = table(n, 6)
    w = (arb(8).sqrt() / arb.pi()) ** (arb(4) / 3)
    product = arb(1)
    total = 0
    cnt = 0
    for j in range(2, n + 1):
        if j > 2:
            product *= rate(j - 1, 1)
        value = arb(0)
        for r in range(1, 7):
            term = c[j].get(r, arb(0)) * factorial(j - r - 1) if j > r else arb(0)
            if j <= 18:
                raw = boxes[r - 1].get(j, arb(0))
                assert raw.overlaps(term)
                cnt += 1
            d = term / product
            assert abs(float(d) - approx[j, r]) < 1.0e-10
            value += d * w ** (r - 1)
            total += 1
        if j in [5, 12, 18, 80, n]:
            print("finite factor", j, value)
    assert value > arb("4.28212") and value < arb("4.28213")
    assert not ordered(2, 5, True)[5].overlaps(boxes[1][5])
    assert not (2 * boxes[2][8]).overlaps(boxes[2][8])
    assert not arb(1).overlaps(value)
    print(
        "ordered comparisons",
        cnt,
        "normalized comparisons",
        total,
        "three mutations rejected",
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    main()
