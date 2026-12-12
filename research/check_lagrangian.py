"""Finite checks for lg:transport and lg:cohomology. No differential estimates."""
from itertools import combinations
from math import comb
from fractions import Fraction


def check_weights(k):
    p = [3**(k - 1)]
    p.extend(p[0] - 3**(j - 1) for j in range(1, k + 1))
    assert p[k] == 0
    for j in range(1, k + 1):
        exponent = p[j - 1] - 1 - Fraction(p[0] + p[j], 2)
        assert exponent >= Fraction(-1, 2)
    # eta_j - eta_{j-1} contributions for a zero-sum coefficient derivative
    for l in range(k):
        derivative = [int(i == l) - int(i == k) for i in range(k + 1)]
        primitive = [sum(derivative[:j]) for j in range(k + 2)]
        assert [primitive[i] - primitive[i + 1] for i in range(k + 1)] == [
            -x for x in derivative
        ]


def check_crossings(N, d):
    # Vandermonde hyperplanes L_i evaluated at intersection J give prod_{j in J}(i-j)
    corners = list(combinations(range(1, d), N))
    assert len(corners) == comb(d - 1, N)
    for a in corners:
        vals = {}
        for i in range(1, d):
            vals[i] = 1
            for j in a:
                vals[i] *= i - j
        for b in corners:
            entry = 1
            for i in range(1, d):
                if i not in b:
                    entry *= vals[i]
            assert (entry != 0) == (a == b)
    return len(corners)**2


if __name__ == "__main__":
    for k in range(1, 33):
        check_weights(k)
    count = sum(check_crossings(N, d) for N in range(3, 8)
                for d in range(N + 2, N + 5))
    print(f"PASS: 32 weight paths, {count} limiting residue matrix entries")
    print("n=3, d=6:", comb(5, 4), "independent classes,", comb(6, 4), "lines")
