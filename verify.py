"""Check rational periodic power diagrams, identities, and rejection controls."""

import json
import sys
from fractions import Fraction as Q
from math import ceil
from itertools import product
import sympy as sp


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(k, a):
    return (k * a[0], k * a[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def norm(a):
    return a[0] ** 2 + a[1] ** 2


def clip(poly, v, c):
    # Retain v dot X <= c in a counterclockwise polygon.
    def f(x):
        return x[0] * v[0] + x[1] * v[1] - c

    out = []
    for x, y in zip(poly, poly[1:] + poly[:1]):
        a, b = f(x), f(y)
        if a <= 0:
            out.append(x)
        if a * b < 0:
            out.append(add(x, mul(a / (a - b), sub(y, x))))
    return out


def moments(poly):
    area = second = 0
    for x, y in zip(poly, poly[1:] + poly[:1]):
        C = det(x, y)
        area += C / 2

        def u(k):
            return x[k] ** 2 + x[k] * y[k] + y[k] ** 2

        second += C * (u(0) - u(1)) / 24
    return area, second


def analyze(basis, sites):
    a, b = [tuple(map(Q, row)) for row in basis]
    if len(a) != 2 or len(b) != 2 or det(a, b) <= 0 or not sites:
        raise ValueError("basis or empty list")
    area = det(a, b)
    poly = [(Q(0), Q(0)), a, add(a, b), b]
    lo = [min(x[k] for x in poly) - 1 for k in range(2)]
    hi = [max(x[k] for x in poly) + 1 for k in range(2)]

    # Cover all copies within distance 1 of the parallelogram.
    def span(u):
        M = 1 + ceil((abs(u[0]) + abs(u[1])) / area)
        return range(-M, M + 1)

    copies = []
    seen = set()
    for row in sites:
        x, y, h = map(Q, row)
        z = (x, y)
        if not (
            0 <= det(z, b) < area and 0 <= det(a, z) < area and h >= 0 and z not in seen
        ):
            raise ValueError("penalty, representative or repetition")
        seen.add(z)
        for i, j in product(span(b), span(a)):
            w = add(z, add(mul(i, a), mul(j, b)))
            if all(lo[k] <= w[k] <= hi[k] for k in range(2)):
                copies.append((w, h))
    total = moment = 0
    for z, h in copies:
        cell = poly
        for w, k in copies:
            if w == z:
                continue
            cell = clip(cell, mul(2, sub(w, z)), norm(w) - norm(z) + k - h)
            if not cell:
                break
        if not cell:
            continue
        local = [sub(x, z) for x in cell]
        if any(norm(x) + h > 1 for x in local):
            raise ValueError("coverage")
        size, val = moments(local)
        assert size >= 0
        total += size
        moment += val
    assert total == area
    return len(sites) / area, moment / area


def compare(q, J):
    # Sign of J - F(q). Inputs rational; q from a verified covering.
    assert q > 0 and 27 * q * q >= 4
    if J < 0:
        return -1
    if J >= Q(1, 6):
        return 1
    D = (5 + sp.sqrt(1 + 48 * sp.Rational(J))) / 4
    val = sp.expand(1 - 4 * sp.Rational(q) ** 2 * D**3 * (2 - D))
    if val == 0:
        return 0
    if val.is_positive:
        return 1
    if val.is_negative:
        return -1
    raise ArithmeticError("unresolved sign")


def algebra():
    s, D = sp.symbols("s D", positive=True)
    b = sp.sqrt(2 * D - D**2)
    q = 1 / (2 * D * b)
    F = (D - 1) * (2 * D - 3) / 6
    L = 1 - s * b / D
    J = sp.integrate(L**3 / 3 - L * s**2, (s, 0, b)) / (D * b)
    assert sp.simplify(J - F) == 0
    assert sp.factor((sp.Rational(1, 6) - F) * q**2 - (2 * D - 1) / (24 * D**3)) == 0
    z = D - sp.Rational(3, 2)
    fp = sp.diff(F, D) / sp.diff(q, D)
    fpp = sp.diff(fp, D) / sp.diff(q, D)
    assert (
        sp.factor(
            fpp
            + 2
            * D**4
            * (D - 2) ** 2
            * (32 * z**3 + 14 * z**2 + sp.Rational(3, 2))
            / (3 * (2 * D - 3) ** 3)
        )
        == 0
    )
    print("moment, high-density deficit and concavity exact")
    x, y, z = sp.symbols("x y z")
    edges = [(x, y), (y, z), (z, x)]
    P = x * x + y * y + z * z + x * y + y * z + z * x
    assert (
        sp.factor(sum((b / a - a / b) * (a * a - a * b + b * b - P) for a, b in edges))
        == 0
    )
    H = (x + y + z) * (1 / x + 1 / y + 1 / z)
    W = ((x - y) * (y - z) * (z - x) / (x * y * z)) ** 2
    C = ((x + y + z) ** 3 / (x * y * z) + (1 / x + 1 / y + 1 / z) ** 3 * x * y * z) / 2
    assert sp.factor(-W - 27 + 18 * H + H**2 - 8 * C) == 0
    assert (
        sp.factor(
            P * P.subs({x: 1 / x, y: 1 / y, z: 1 / z}, simultaneous=True)
            - (3 * H**2 - 14 * H + 27 + W) / 4
        )
        == 0
    )
    print("signed triangle and discriminant identities exact")


def checks():
    algebra()
    for D, b in [(Q(8, 5), Q(4, 5)), (Q(9, 5), Q(3, 5)), (Q(25, 13), Q(5, 13))]:
        q, j = analyze([[2 * D, 0], [0, 2 * b]], [[0, 0, 0], [D, b, 0]])
        assert (
            q == 1 / (2 * D * b)
            and j == (D - 1) * (2 * D - 3) / 6
            and compare(q, j) == 0
        )
        assert compare(q, j + Q(1, 10**20)) == 1 and compare(q, j - Q(1, 10**20)) == -1
        print("equality and sign controls", D, q, j)
    q, j = analyze([[1, 0], [0, 1]], [[0, 0, 0], ["1/2", "1/3", "1/8"]])
    print("unequal penalties", q, j, compare(q, j))
    assert compare(q, j) < 0
    q, j = analyze([[1, 0], ["1/3", 1]], [[0, 0, 0]])
    assert compare(q, j) < 0
    print("skew lattice", q, j)
    cases = [
        ([[1, 0], [0, 1]], [[0, 0, -1]]),
        ([[1, 0], [0, 1]], [[0, 0, 0], [0, 0, 1]]),
        ([[1, 0], [0, 1]], [[1, 0, 0]]),
        ([[1, 0], [1, 0]], [[0, 0, 0]]),
        ([[2, 0], [0, 2]], [[0, 0, 0]]),
        (
            [["18/5", 0], [0, "6/5"]],
            [[0, 0, 0], ["9/5", "3/5", "1/100000000000000000000"]],
        ),
    ]
    for basis, sites in cases:
        try:
            analyze(basis, sites)
        except ValueError as e:
            print("rejected", e)
            continue
        raise AssertionError("invalid case accepted")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        checks()
    else:
        with open(sys.argv[1]) as fp:
            data = json.load(fp, parse_float=Q)
        q, j = analyze(**data)
        print("q", q, "J", j, "sign(J-F)", compare(q, j))
