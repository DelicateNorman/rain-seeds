"""Coefficients of the genealogy factor; point values here are diagnostics."""

from math import log
import numpy as np
from scipy.special import gammaln
from scipy.optimize import brentq
from scipy.integrate import quad


def K(i, j):
    u, v = np.cbrt(i), np.cbrt(j)
    return (u + v) ** 3 * abs(u - v)


def action(a):
    # log(1+a/x^q)=log(a+x^q) - q log x
    q = 4 / 3
    return (
        q
        + quad(
            lambda x: log(a + x**q) - a / (a + x**q),
            0,
            1,
            epsabs=1.0e-12,
            epsrel=1.0e-12,
        )[0]
    )


def table(n, rmax):
    # Array entry (j,r) gives the coefficient of w^(r-1) in D_j.
    c = np.zeros((n + 1, rmax + 1))
    c[2, 1] = 1.0
    logW = np.zeros(n + 1)
    for j in range(3, n + 1):
        logW[j] = logW[j - 1] + log(K(j - 1, 1))
    for j in range(3, n + 1):
        c[j] = c[j - 1]
        for small in range(2, (j + 1) // 2):
            i = j - small
            # K W_i W_l / W_j times the factorial from interleaving.
            for a in range(1, min(rmax - 1, i // 2) + 1):
                for b in range(1, min(rmax - a, small // 2) + 1):
                    logweight = (
                        log(K(i, small))
                        + logW[i]
                        + logW[small]
                        - logW[j]
                        + gammaln(j - a - b - 1)
                        - gammaln(i - a)
                        - gammaln(small - b)
                    )
                    c[j, a + b] += np.exp(logweight) * c[i, a] * c[small, b]
    return c


if __name__ == "__main__":
    q = 4 / 3
    ainf = (np.sin(np.pi / q) / (np.pi * (1 - 1 / q))) ** q
    a = brentq(lambda w: action(w) - 5, 5, 200)
    asmall = a / 5**q
    print("a(infty), a(1/5), tilt over b^q", ainf, asmall, a)
    assert a > 32
    c = table(250, 6)
    assert np.all(c[1:] >= 0)
    np.testing.assert_allclose(c[5, 2], K(3, 2) / (K(3, 1) * K(4, 1)), rtol=1.0e-12)
    assert c[4, 2] == 0
    for j in [5, 8, 12, 20, 40, 80, 160, 250]:
        print("mass", j, "coefficients", *[f"{x:.11g}" for x in c[j, 1:]], flush=True)
        for w in [ainf, asmall]:
            print(
                "partial multiplier",
                j,
                w,
                np.polynomial.polynomial.polyval(w, c[j, 1:]),
            )
