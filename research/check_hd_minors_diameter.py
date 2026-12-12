"""Finite exact checks for hd:tiny-minors and hd:diam. No PDE or GH test."""
from itertools import product
from math import prod

from sympy import Matrix, Rational, diag


def check_minors():
    cases = 0
    t, delta = Rational(1, 16), Rational(1, 4)
    e = delta * t
    for r in range(1, 7):
        for x in product((0, Rational(1, 16), Rational(1, 4)), repeat=r):
            # Positive rational stand-ins for A_i. Never divide by x_i.
            q = []
            for i, xi in enumerate(x):
                u = xi**2
                a = 7 + i
                q.append((e * a + u) / (a * (u + e))**2)
            dz = Matrix([prod(x[:i] + x[i+1:]) / t for i in range(r)])
            full = t**2 * (diag(*q) + dz * dz.T / delta**2).det()
            terms = [v**2 * h for v, h in zip(x, q)]
            swapped = sum(prod(terms[:i] + terms[i+1:])
                          for i in range(r)) / delta**2
            assert full == t**2 * prod(q) + swapped and full > 0
            assert (swapped == 0) == (x.count(0) >= 2)
            cases += 1
    return cases


def parity_minimum(n, odd, required):
    # Truncate total variation at required. Larger values in a single
    # track never improve a square cost once this threshold is met.
    states = {0: 0}
    for j in range(n):
        new = {}
        for total, cost in states.items():
            for m in range(int(j < odd), required + 2, 2):
                k = min(required, total + m)
                value = cost + m*m
                new[k] = min(new.get(k, value), value)
        states = new
    return states[required]


def check_diameters():
    cases = 0
    for N in range(3, 16):
        for d in range(N+2, 2*N+2):
            q = max(2*N-d, 0)
            lower = parity_minimum(N-1, q, min(d, 2*N))
            # Track lengths of the upper construction at the claimed pair.
            lengths = ([3] + [1]*(q-1) + [2]*(N-q-1) if q
                       else [4] + [2]*(N-2))
            assert len(lengths) == N-1 and sum(lengths) == min(d, 2*N)
            target = 4*N+4-3*q if q else 4*N+8
            assert lower == sum(m*m for m in lengths) == target
            cases += 1
    return cases


if __name__ == "__main__":
    print("mixed determinant cases", check_minors())
    print("diameter parity cases", check_diameters())
