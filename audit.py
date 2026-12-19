"""Numerical stress tests, independent from the rational clipping checker."""

import numpy as np
from scipy.spatial import ConvexHull, SphericalVoronoi
from scipy.optimize import brentq


def curve(q):
    if q < 2 / (3 * np.sqrt(3)) - 1e-10:
        raise ValueError("density")
    D = (
        brentq(lambda d: 4 * q * q * d**3 * (2 - d) - 1, 1.5, 2)
        if q > 2 / (3 * np.sqrt(3))
        else 1.5
    )
    return (D - 1) * (2 * D - 3) / 6


def cells(rect, c, h):
    # Lift a replicated periodic pattern and project the lower hull.
    copies = np.array([(x, y) for x in range(-2, 3) for y in range(-2, 3)]) * rect
    U = (copies[:, None, :] + c).reshape(-1, 2)
    Z = np.sum(U**2, axis=1) + np.tile(h, 25)
    hull = ConvexHull(np.column_stack([U, Z]))
    ids = np.arange(12 * len(c), 13 * len(c))
    out = []
    for i in ids:
        eq = hull.equations[(hull.simplices == i).any(axis=1)]
        if not len(eq):
            continue
        assert np.all(eq[:, 2] < -1e-10)
        corners = -eq[:, :2] / (2 * eq[:, 2, None])
        v = corners - corners.mean(axis=0)
        out.append(
            (corners[np.argsort(np.arctan2(v[:, 1], v[:, 0]))] - U[i], h[i % len(c)])
        )
    return out


def score(rect, c, h):
    # A fan from an interior point; the midpoint rule on all three edges
    # integrates degree-two polynomials on a triangle exactly.
    cost = area = 0.0
    mom = np.zeros((2, 2))
    for x, t in cells(rect, c, h):
        cost = max(cost, (x * x).sum(axis=1).max() + t)
        u = x.mean(axis=0)
        y = np.roll(x, 1, axis=0)
        weights = (
            np.abs(
                (x[:, 0] - u[0]) * (y[:, 1] - u[1])
                - (x[:, 1] - u[1]) * (y[:, 0] - u[0])
            )
            / 2
        )
        area += weights.sum()
        for m in [(x + y) / 2, (u + x) / 2, (y + u) / 2]:
            mom += m.T @ (weights[:, None] * m) / 3
    assert abs(area - np.prod(rect)) < 1e-8
    j = (mom[0, 0] - mom[1, 1]) / (2 * area)
    best = np.ptp(np.linalg.eigvalsh(mom)) / (2 * area)
    return j, cost, len(c) * cost / area, best / cost


def planes():
    rng = np.random.default_rng(119)
    j, _, _, _ = score(
        np.ones(2), np.array([[0.0, 0.0], [0.5, 1 / 3]]), np.array([0.0, 0.125])
    )
    assert abs(j + 625 / 165888) < 1e-12
    print("unequal penalty check", j)
    for D in [1.6, 1.8, 25 / 13]:
        b = np.sqrt(2 * D - D * D)
        j, cost, q, best = score(
            np.array([2 * D, 2 * b]), np.array([[0.0, 0.0], [D, b]]), np.zeros(2)
        )
        assert max(abs(j - curve(q)), abs(cost - 1), abs(j - best)) < 1e-11
        print("stagger", D, j, cost)
    for group in ["ordinary", "weighted", "perturbed"]:
        gaps = []
        for _ in range(600):
            if group == "perturbed":
                D = rng.uniform(1.51, 1.97)
                b = np.sqrt(2 * D - D * D)
                rect = np.array([2 * D, 4 * b])
                c = np.array(
                    [[0, 0], [D, b], [0, 2 * b], [D, 3 * b]]
                ) + 0.013 * rng.normal(size=(4, 2))
                c = (c + 0.06) % rect
                h = rng.uniform(0, 0.01, len(c))
            else:
                rect = np.array([rng.uniform(0.65, 1.6), 1.0])
                c = rng.random((rng.integers(2, 10), 2)) * rect
                h = (
                    rng.uniform(0, 0.14, len(c))
                    if group == "weighted"
                    else np.zeros(len(c))
                )
            _, cost, q, best = score(rect, c, h)
            gaps.append(curve(q) - best)
        print(group, len(gaps), "minimum numerical gap", min(gaps))
        assert min(gaps) > -1e-9


def normals(N):
    # Mirrored rings with systematic azimuthal drift, plus two polar sites.
    ring = np.arange(1, N + 1)[:, None]
    t = ring * np.pi / (2 * N + 1)
    phi = (np.arange(4 * N) + 0.24 * ring) * np.pi / (2 * N)
    north = np.stack(
        [
            np.sin(t) * np.cos(phi),
            np.sin(t) * np.sin(phi),
            np.cos(t) + np.zeros_like(phi),
        ],
        axis=2,
    ).reshape(-1, 3)
    north = np.vstack([north, [0.0, 0.0, 1.0]])
    return np.vstack([north, north * [1, 1, -1]])


def sphere(N):
    n = normals(N)
    vor = SphericalVoronoi(n)
    vor.sort_vertices_of_regions()
    index = np.repeat(np.arange(len(n)), [len(r) for r in vor.regions])
    v = n[index]

    def dot(x, y):
        return np.sum(x * y, axis=1)

    def vert(indices):
        u = vor.vertices[indices]
        return u / dot(u, v)[:, None]

    x = vert(np.concatenate(vor.regions))
    y = vert(np.concatenate([np.roll(r, 1) for r in vor.regions]))
    a2 = 1 - 1 / max(dot(x, x))
    area = np.abs(dot(np.cross(x - v, y - v), v)) / 2
    z = (v + x + y) / 3
    horizontal = np.hypot(v[:, 0], v[:, 1])
    direct = (np.cross(z, v)[:, 2] * area * horizontal).sum()
    # Pull spherical quadrature back to a triangle on a face.
    rule, weights = np.polynomial.legendre.leggauss(10)
    integral = leading = solid = 0.0
    for s, ws in zip(0.5 + 0.5 * rule, weights / 2):
        for t, wt in zip(0.5 + 0.5 * rule, weights / 2):
            r = v + t * ((1 - s) * (x - v) + s * (y - v))
            u = r / np.sqrt(dot(r, r))[:, None]
            g = dot(u, v)
            dw = ws * wt * 2 * area * t * g**3
            solid += dw.sum()
            p = v - g[:, None] * u
            kcross = np.cross(u, p)[:, 2]
            sine = np.hypot(u[:, 0], u[:, 1])
            integral += np.dot(dw, kcross * (horizontal - sine) / g**4)
            leading += np.dot(dw, kcross * u[:, 2] * (-p[:, 2] / sine))
    print(
        "rings",
        N,
        "faces",
        len(n),
        "a",
        np.sqrt(a2),
        "T/a^2",
        direct / a2,
        "leading",
        leading / a2,
        "cross-check",
        abs(integral - direct),
        "area error",
        abs(solid - 4 * np.pi),
    )
    assert (
        abs(solid - 4 * np.pi) < 1e-9
        and abs(integral - direct) < 2e-9
        and abs(direct / a2) > 0.001
    )


def allocations():
    # Numerical search for witnesses, followed by interval checks.
    from flint import arb, ctx

    ctx.prec = 128
    pi = arb.pi()
    S = 2 * pi * (arb(7) / 6).gamma() * (arb(2) / 3).gamma() / (arb(11) / 6).gamma()
    print("S", S, "correction", S**3 / 64)
    n = 128
    z = np.arange(n + 1) / n
    weights = -np.diff((1 - z * z) ** 1.5) * n / 3

    def propose(eta):
        lo = np.zeros(n)
        hi = np.ones(n) / np.sqrt(3)
        for _ in range(54):
            t = (lo + hi) / 2
            fp = 16 * t**3 * (3 - 5 * t * t) / (3 * (1 + t * t) ** 4 * (1 - 3 * t * t))
            mask = weights * fp > eta
            lo = np.where(mask, lo, t)
            hi = np.where(mask, t, hi)
        return hi

    def budget(eta):
        t = propose(eta)
        return 4 * np.pi * np.mean((1 + t * t) ** 2 / (8 * t))

    results = []
    for limit in [5, 6, 8, 12, 20, 50]:
        eta = brentq(lambda x: budget(x) - limit + 1e-7, 1e-8, 100, xtol=1e-16)
        digits = np.rint(propose(eta) * 10**12).astype(np.int64)
        cost = arb(0)
        obj = arb(0)

        def primitive(i):
            a = 1 - (arb(i) / n) ** 2
            return a * a.sqrt()

        for i, t0 in enumerate(digits):
            t = arb(int(t0)) / 10**12
            assert t > 0 and 3 * t * t < 1
            D = 2 / (1 + t * t)
            cost += 4 * pi * (1 + t * t) ** 2 / (8 * t * n)
            obj += (
                4
                * pi
                / 3
                * (primitive(i) - primitive(i + 1))
                * (D - 1)
                * (2 * D - 3)
                / 6
            )
        bound = 2 * pi / 9 - S**3 / (64 * limit**2)
        assert cost < limit and obj < bound
        lower = int(float(obj) * 10**8)
        upper = int(float(bound) * 10**8) + 1
        assert lower < obj * 10**8 and upper > bound * 10**8
        print("budget", limit, "outward in 1e-8 units", lower, upper)
        results.append((limit, lower / 1e8, upper / 1e8))
    return np.array(results)


if __name__ == "__main__":
    planes()
    for n in [3, 5, 10, 20]:
        sphere(n)
    allocations()
