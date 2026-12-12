"""Finite checks for lg:transport, lg:cohomology, lg:relative, lg:profile, lg:radial, lg:inc, lg:thin, lg:star-leaves, lg:faces-model, lg:normalized, lg:direct and lg:direct-mass."""
from itertools import combinations, product
from math import comb, exp, log, pi, sqrt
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


def check_incidence(n, d):
    small = list(combinations(range(d), n))
    large = list(combinations(range(d), n + 1))
    graph = {v: set() for v in small + large}
    for a in large:
        for b in combinations(a, n):
            graph[a].add(b)
            graph[b].add(a)
    edges = sum(map(len, graph.values())) // 2
    reached = set()
    pending = [small[0]]
    while pending:
        u = pending.pop()
        if u not in reached:
            reached.add(u)
            pending.extend(graph[u] - reached)
    assert len(reached) == len(graph)
    rank = edges - len(graph) + 1
    assert rank == n * comb(d, n + 1) - comb(d, n) + 1
    if n == 3:
        # Triangles through vertex 0 have distinct edges opposite 0.
        pivots = {a[1:] for a in large if a[0] == 0}
        cycles = {b[1:] for b in small if b[0] == 0}
        assert len(small) - len(pivots) == len(cycles) == comb(d - 1, 2)
    return rank


def check_profile(r, L, ell, q):
    # Independent log-depth solve for m(v_j)-m(v_k)=q with all j != k equal.
    def m_and_D(s):
        a = min(s, L / 2)
        x, y = exp(a - s), exp(a - L / 2)
        A = 2 + a - log(x + y)
        return (4 * pi * x / ((x + y) * A),
                4 * pi * (x * y / A + x * x / A**2) / (x + y)**2)

    def solve(z):
        lo, hi = 1.0, (L - z) / r
        assert m_and_D(lo)[0] - m_and_D(L - z - (r - 1) * lo)[0] > q
        for _ in range(80):
            u = (lo + hi) / 2
            if m_and_D(u)[0] - m_and_D(L - z - (r - 1) * u)[0] > q:
                lo = u
            else:
                hi = u
        u = (lo + hi) / 2
        m, d = m_and_D(u)
        eta, dk = m_and_D(L - z - (r - 1) * u)
        assert abs(m - eta - q) < 1e-11
        return eta, 1 / ((r - 1) / d + 1 / dk)

    step = 1e-3
    derivative = (solve(ell + step)[0] - solve(ell - step)[0]) / (2 * step)
    exact = solve(ell)[1]
    assert abs(derivative / exact - 1) < 2e-6
    return exact


def check_radial(r, h, rho):
    # Real radial metric b(rho) = 1 + rho^2. Set h equal smallest moments.
    L = 48
    T = exp(-L / 2)
    zs = [0.0] * h + [0.13 * i for i in range(1, r - h + 1)]
    center = (2 * log(rho) - L - sum(zs)) / r

    def moment(w):
        v = exp(w)
        return 4 * pi * v / ((v + T) * (2 - log(v + T)))

    eta = moment(center)
    q = [moment(center + z) - eta for z in zs]

    def event(offset):
        logs, reciprocal = [], 0.0
        for qi in q:
            lo, hi = -100.0, 0.0
            for _ in range(65):
                mid = (lo + hi) / 2
                if moment(mid) > eta + qi + offset:
                    hi = mid
                else:
                    lo = mid
            w = (lo + hi) / 2
            v = exp(w)
            m = moment(w)
            logs.append(w)
            reciprocal += 1 / (m * (T / (v + T) + m / (4 * pi)))
        dst = exp((L + sum(logs)) / 2)
        # pi*(src**2 + src**4/2) = pi*(dst**2 + dst**4/2) + eta.
        area = pi * (dst**2 + dst**4 / 2) + eta + offset
        src = sqrt(sqrt(1 + 2 * area / pi) - 1)
        return src, dst, reciprocal

    a, b, j = event(0)
    assert abs(b / rho - 1) < 1e-11 and a > b
    eps = 1e-5 / j
    x, y, _ = event(eps)
    xx, yy, _ = event(-eps)
    derivative = (y - yy) / (x - xx)
    expected = (2 * pi * a * (1 + a**2)) / (2 * pi * b * (1 + b**2) + 2 / (b * j))
    assert abs(derivative / expected - 1) < 5e-6



def check_incidence_transport(r, e, h, winding):
    # f(y)=y, primitive Im(conj(y)*dy). In the u phases the full moments
    # include 2*pi*|y|^2. Check both endpoint maps against these moments.
    A = 4.0
    rho = 0.2
    annuli = [-2.0 - i / 3 for i in range(e)]
    logs = [-33.0] * h + [-31.0 + i / 2 for i in range(r - h)] + annuli
    L = 2 * log(rho) - sum(logs)
    T = exp(-L / 2)
    matrix = [[0 for _ in range(e)] for _ in range(r)]
    for k in range(e):
        matrix[k % r][k] += 1 + winding
        matrix[(k + 1) % r][k] -= winding

    def moment(w):
        v = exp(w)
        return 4 * pi * v / ((v + T) * (A - log(v + T)))

    def inverse(m):
        lo, hi = -150., 0.
        assert moment(lo) < m < moment(hi)
        for _ in range(65):
            w = (lo + hi) / 2
            if moment(w) < m:
                lo = w
            else:
                hi = w
        return (lo + hi) / 2

    initial = [moment(w) for w in logs]
    eta0 = min(initial)
    q = [z - eta0 for z in initial]
    nu = [q[r+k] - sum(matrix[i][k]*q[i] for i in range(r)) for k in range(e)]
    v = [inverse(z) for z in nu]
    conserved = eta0 + 2 * pi * rho**2
    lo, hi = 0., conserved
    for _ in range(65):
        eta1 = (lo + hi) / 2
        x = [inverse(z + eta1) for z in q[:r]]
        y2 = exp(L + sum(x))
        if eta1 + 2 * pi * y2 < conserved:
            lo = eta1
        else:
            hi = eta1
    new_logs = [x[i] - sum(matrix[i][k]*v[k] for k in range(e))
                for i in range(r)] + v
    new_area = 2 * pi * exp(L + sum(new_logs))
    target = [moment(w) for w in x]
    target += [moment(v[k]) + sum(matrix[i][k]*target[i] for i in range(r))
               for k in range(e)]
    err = max(abs(m1 + new_area - m0 - 2*pi*rho**2)
              for m0, m1 in zip(initial, target))
    assert err < 1e-10, (r, e, h, winding, err)
    return err


def check_sparse_projection(n, h):
    # Rational coordinates with ties near and below the n-skeleton.
    # The last input is the weight of a point in the ambient simplex.
    b = [Fraction(i + 1, h * (h + 1) // 2) for i in range(h)]
    b += [Fraction(0)] * (n + 5 - h)
    extra = [1 + (i % 3) for i in range(len(b))]
    eps = Fraction(1, 1000 * n * n)
    data = [(1 - eps)*v + eps*Fraction(a, sum(extra)) for a, v in zip(extra, b)]

    def retract(point):
        threshold = sorted(point, reverse=True)[n + 1]
        w = [max(Fraction(0), v - threshold) for v in point]
        return [v / sum(w) for v in w]

    out = retract(data)
    assert retract(b) == b and retract(out) == out
    assert sum(out) == 1 and sum(v > 0 for v in out) <= n + 1
    assert retract(data[::-1]) == out[::-1]
    assert sum(abs(x-y) for x,y in zip(out,b)) <= 8*(n+1)*eps
    # Vertex images of the affine difference map D are the unit
    # vectors and minus their sum. The determinant of I + 11^t is n+2.
    m = n + 1
    rows = [[1 + int(i == j) for j in range(m)] for i in range(m)]
    det = Fraction(1)
    for i in range(m):
        assert rows[i][i] != 0
        det *= rows[i][i]
        for j in range(i+1, m):
            scale = Fraction(rows[j][i], rows[i][i])
            rows[j] = [y-scale*x for x,y in zip(rows[i], rows[j])]
    assert det == n+2


def check_flag_periods(size):
    # Write a chain J < I < K as (J,E,D,outside). Test each generator
    # of H_1 of the residual angular torus, including both infinity shifts.
    from itertools import product

    count = 0
    for labels in product(range(4), repeat=size):
        groups = [[i for i, label in enumerate(labels) if label == k]
                  for k in range(4)]
        j, e, d, outside = groups
        if not (j and e and d and outside):
            continue
        hj, hi = min(e+d+outside), min(d+outside)
        q = [Fraction((i+1)**2, 10000) for i in range(size)]
        q[j[0]] = 0
        qj = sum(q[i] for i in j)
        qi = qj + sum(q[i] for i in e)
        nu = {a: q[a] + (hj == a)*qj for a in e+d}
        for axis in e+d:
            base = nu[axis]
            through = sum(nu[a]*((a == axis)-int(hi == axis and axis in d))
                          for a in e)
            through += sum((q[a] + (hi == a)*qi)*(a == axis) for a in d)
            assert base == through
            normal = -int(hi == axis and axis in d)
            normal -= sum((hj == a)*((a == axis)+normal) for a in e)
            assert normal == -int(hj == axis)
            count += 1
    return count


def check_splice(L, z):
    # z=v/sqrt(T) spans both ends of the smoothing interval.
    # Use a smooth monotone cutoff chi and differentiate with respect to log v.
    def data(z):
        v, t = z * exp(-L/4), exp(-L/2)
        den = 12 - log(v+t)
        cap = 4*pi*v/((v+t)*den)
        dcap = cap*(t + v/den)/(v+t)
        exact = 4*pi/(12 - log(v))
        if z <= 1:
            chi = deriv = 0
        elif z >= 2:
            chi, deriv = 1, 0
        else:
            u = exp(-1/(z-1))
            w = exp(-1/(2-z))
            chi = u/(u+w)
            deriv = chi*(1-chi)*z*(1/(z-1)**2 + 1/(2-z)**2)
        value = cap + chi*(exact-cap)
        deriv = dcap + chi*(exact**2/(4*pi)-dcap) + deriv*(exact-cap)
        assert value > 0 and 0 < deriv <= 2*value
        assert .99 <= deriv/dcap <= 1.01
        return value, deriv

    step = 1e-4
    finite = (data(z*exp(step))[0] - data(z*exp(-step))[0])/(2*step)
    err = abs(finite / data(z)[1] - 1)
    assert err < 1e-6, (L, z, err)
    return err


def check_aggregate_volume(n, d):
    # In units of the total line area. Integrate the predicted cut volumes
    # over the min=0 chambers by successive finite differences. Multiply by n!.
    eps = Fraction(1, 4*d)
    total = 0
    for r in range(1, n+2):
        chamber = sum((-1)**l * comb(r-1, l)*(1-(d-r+l)*eps)**n
                      for l in range(r))
        assert chamber > 0
        total += comb(d, r)*r*chamber
    assert total == d


def check_cubical_seams(d):
    # Use the normalized logarithmic parameter on the high side.
    # Reconstruct the low side via the successive cones, allowing all ties.
    delta = Fraction(1, 3)
    N = d - 2
    grid = (0, delta/2, delta, (1+delta)/2, 1)
    tests = 0
    for w in product(grid, repeat=d):
        if max(w) != 1 or sum(bool(x) for x in w) > N:
            continue
        high = {j for j, x in enumerate(w) if x > delta}
        ties = {j for j, x in enumerate(w) if x == delta}
        for k in range(len(ties)+1):
            for chosen in combinations(ties, k):
                active = high.union(chosen)
                u = {j: (w[j]-delta)/(1-delta) for j in active}
                z = {j: x/delta for j, x in enumerate(w) if j not in active and x}
                assert max(u.values()) == 1 and len(z) <= N-len(active)
                face = {}
                radius = Fraction(1)
                while z:
                    step = max(z.values())
                    assert 0 < step <= 1
                    radius *= step
                    block = {j for j in z if z[j] == step}
                    if not face:
                        assert (block if step == 1 else set()) == ties-active
                    face.update({j: radius for j in block})
                    z = {j: x/step for j, x in z.items() if j not in block}
                back = tuple(delta+(1-delta)*u[j] if j in active
                             else delta*face.get(j, 0) for j in range(d))
                assert back == w
                tests += 1
    return tests


if __name__ == "__main__":
    for k in range(1, 33):
        check_weights(k)
    count = sum(check_crossings(N, d) for N in range(3, 8)
                for d in range(N + 2, N + 5))
    print(f"PASS: 32 weight paths, {count} limiting residue matrix entries")
    print("n=3, d=6:", comb(5, 4), "independent classes,", comb(6, 4), "lines")
    ranks = {(n, d): check_incidence(n, d) for n in range(2, 9)
             for d in range(n + 3, n + 7)}
    assert ranks[3, 6] == 26 and comb(5, 2) == 10
    print(f"PASS: {len(ranks)} incidence graphs, sextic joined/remaining ranks 26/10")
    ratios = []
    for r in range(2, 7):
        for ell in (0, -10, -100, -250):
            for L in (240, 480, 720):
                ratios.append(check_profile(r, L, ell, 0.8) / check_profile(r, L, ell, 0))
    print(f"PASS: {2 * len(ratios)} profile derivatives, largest ratio {max(ratios):.4g}")
    tests = [(r, h, rho) for r in range(2, 7) for h in range(1, r + 1)
             for rho in (0.02, 0.1, 0.3, 0.7)]
    for data in tests:
        check_radial(*data)
    print(f"PASS: {len(tests)} radial area derivatives over all tie multiplicities r=2..6")

    errors = [check_incidence_transport(r, e, h, winding)
              for r in range(1, 6) for e in (1, 2, 3)
              for h in range(1, r+1) for winding in (-2, 0, 1)]
    print(f"PASS: {len(errors)} changes of normal variables, max full moment error {max(errors):.4g}")

    cases = [(n, h) for n in range(2, 13) for h in range(1, n+2)]
    for case in cases:
        check_sparse_projection(*case)
    print(f"PASS: {len(cases)} rational skeleton retractions and affine ranks")

    tests = sum(check_flag_periods(d) for d in range(5, 8))
    print(f"PASS: {tests} three-stage angular and moment period identities")

    errors = [check_splice(L, k/32) for L in (80, 200, 380, 640)
              for k in range(16, 81)]
    print(f"PASS: {len(errors)} spliced derivatives, max relative error {max(errors):.4g}")

    samples = [(n, d) for n in range(2, 14) for d in range(n+3, n+9)]
    for n, d in samples:
        check_aggregate_volume(n, d)
    print(f"PASS: {len(samples)} total volumes from residual faces")

    tests = sum(check_cubical_seams(d) for d in (5, 6))
    print(f"PASS: {tests} cubical charts including all seam choices on the test grid")
