"""Exact sample intervals, local visit and gap tests for windows.md."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")


def bridge(a, b, rho):
    xs = []
    step = (1 + rho) / 2
    while b >= rho * a:
        a *= step
        xs.append(a)
    return xs


def template(stage):
    rho = Q(5, 4) + Q(1, 8 * stage)
    eta = Q(1, 1000 * stage)
    left = [Q(1, 4)]
    for a, b in [(Q(1, 2), Q(5, 8)), (Q(2, 3), Q(3, 4)),
                 (Q(13, 15), Q(9, 10)), (Q(1), Q(1))]:
        left.extend(bridge(left[-1], a - eta, rho))
        left.append(a - eta)
        if b != 1:
            left.append(b + eta)
    right = [Q(5, 4), Q(3, 2), Q(9, 5), Q(21, 10)]
    right.extend(bridge(right[-1], Q(5), rho))
    rng = Random(999 * stage)
    jitter = eta / 100
    def perturb(x):
        return x + jitter * Q(rng.randrange(-99, 100), 100)
    centers = [perturb(x) for x in left + right]
    diffs = {2 * s - t for s, t in product(centers, repeat=2)
             if s > Q(1, 2) and t > 1}
    epsilon = min([Q(1, 12)] + [abs(d) / 4 for d in diffs])
    assert epsilon > 0
    centers = bridge(epsilon, centers[0], rho) + centers
    radius = min(epsilon, eta) / 10**8
    assert all(b < rho * a for a, b in zip(
        [epsilon] + centers, centers + [Q(5)]))
    bands = [(x - radius, x + radius) for x in centers]
    assert all(l > 0 and h < 5 and not (l <= 1 <= h) for l, h in bands)
    # Strictly inside the gap to the nearest centre on the left end.
    assert epsilon < Q(1, 10)
    lows = [(Q(0), epsilon)] + [(a, b) for a, b in bands if b < 1]
    tested = 0
    for (a, b), (l, r) in product(bands, repeat=2):
        if l < 1:
            continue
        if l <= 2:
            assert b < (2 * l - 1) / 3 or a > r / 2
            assert epsilon < (2 * l - 1) / 3
        if b <= Q(1, 2):
            continue
        for x, y in lows:
            assert 2 * a > r + y or 2 * b < l + x
            tested += 1
    return len(centers), tested


def special():
    order = [3, 2, 1, 4]
    pairs = []
    for a, b in combinations(order, 2):
        c, d = 2 * b - a, 3 * b - 2 * a
        if c in order and order.index(c) > order.index(b):
            assert d == 0
        if 0 not in (c, d) and not set(order).intersection((c, d)):
            if c >= 1 and d >= 1:
                assert b % 2 == 0 if a % 2 != b % 2 else b % 4 == 0
            elif c < 0 and d < 0:
                assert (a, b) == (3, 1)
        pairs.append((a, b, c, d))
    assert 8 % 8 == 0 and 12 % 8 == 4
    for j in range(7):
        seq = order + [8, 12]
        seq.insert(j, 0)
        assert any([x for x in seq if x in row] == row
                   for row in ([3, 2, 1, 0], [0, 4, 8, 12]))
    print("Pairs in special leaf", pairs)


def gap():
    tested = 0
    for k in range(4, 141):
        for t in range(k + 1, 5 * k // 4 + 1):
            assert 6 * t >= 5 * (2 * t - k)
            for s in range((2 * t - k) // 3 + 1, t // 2 + 1):
                a, b = 2 * t - 3 * s, t - 2 * s
                assert 0 <= b < a <= k
                assert a - b == b + s == t - s
                q = (a - b) & (b - a)
                assert a % (2 * q) == -s % (2 * q)
                assert b % (2 * q) == -t % (2 * q)
                tested += 1
    print("Gap witnesses", tested)


for stage in (1, 2, 4, 8, 32, 1024):
    print("Stage, centers, exclusion tests", stage, *template(stage))
special()
gap()
