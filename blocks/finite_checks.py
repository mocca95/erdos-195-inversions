"""Finite projections and local tests for finite.md. Python 3.10+."""
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")


def keyer(bound, special, seed):
    """Choose one binary order, including all specified special splits."""
    rng = Random(seed)
    bits = 1 << (2 * bound + 1).bit_length()
    b = {(m, r): rng.randrange(2)
         for m in (1 << k for k in range(bits.bit_length())) for r in range(m)}
    if special:
        u = special
        b[1, 0] = 1
        m = 2
        while m <= bits:
            b[m, u % m] = 1 - u // m % 2
            b[m, 2 * u % m] = 2 * u // m % 2
            m *= 2
        b[4, 0] = 1

    def key(x):
        k, m = 0, 1
        while m <= bits:
            k = 2 * k + (b[m, x % m] != x // m % 2)
            m *= 2
        return k

    return key


def no_four(order):
    pos = {x: j for j, x in enumerate(order)}
    assert len(pos) == len(order)
    for a, b in combinations(order, 2):
        c, d = 2 * b - a, 3 * b - 2 * a
        if c in pos and d in pos:
            assert not pos[b] < pos[c] < pos[d], (a, b, c, d)


def triple_list(order):
    pos = {x: j for j, x in enumerate(order)}
    return [(x, y, 2 * y - x) for x, y in combinations(order, 2)
            if pos.get(2 * y - x, -1) > pos[y]]


def special_tests():
    leaves = crossings = 0
    for u, trial in product(range(1, 44, 2), range(8)):
        key = keyer(12 * u, u, trial)
        p = sorted(range(1, 4 * u + 1), key=key)
        n = sorted(range(-4 * u + 1, 0), key=key)
        j = p.index(u)
        assert p[j + 1] == 2 * u
        p[j:j + 2] = [2 * u, u]
        assert triple_list(p) == [(3 * u, 2 * u, u)]
        assert not triple_list(n)
        assert key(8 * u) > key(12 * u)
        assert [x for x in p if x in (3 * u, 2 * u, u, 4 * u)] == [
            3 * u, 2 * u, u, 4 * u]
        pos = {x: i for i, x in enumerate(n)}
        for a, b in combinations(p, 2):
            c, d = 2 * b - a, 3 * b - 2 * a
            if c in pos and d in pos:
                crossings += 1
                assert pos[c] < pos[d]
        leaves += 1
    print(leaves, "special orders checked,", crossings, "mixed comparisons")


def finite_projections():
    # Project an ordinary fresh leaf and the following visit to a finite
    # interval. The exterior comparison there is the reverse binary order.
    projections = blocks = 0
    for k, trial in product((8, 12, 16, 20, 24), range(10)):
        radius = 5 * k
        key = keyer(radius, 0, trial)
        p0 = sorted(range(k + 1), key=key)
        p1 = sorted(range(k + 1, radius + 1), key=key, reverse=True)
        n0 = sorted(range(-k, 0), key=key)
        n1 = sorted(range(-radius, -k), key=key, reverse=True)
        p, n = p0 + p1, n0 + n1
        no_four(p + n[::-1])
        no_four(n + p[::-1])
        projections += 1
        small = [x for x in n0 if -x <= k // 4][::-1]
        # All subsets inherit safety at the cut by restriction.
        for cut in range(len(p0), len(p) + 1):
            no_four(p[:cut] + small + p[cut:])
            blocks += 1
    print(projections, "two-visit projections,", blocks, "finite insertion cuts")


def sparse_test():
    # Check every mixed pair/triple of negative magnitudes across two
    # small blocks against the separation bounds of Section 6.
    count = 0
    for t, u in product(range(1, 11), range(1, 18)):
        h = 3 * t + u + 1
        for x in range(1, t + 1):
            for z in range(h + 1, h + 13):
                assert z - 2 * x > u
                assert 2 * x < z and 3 * x < z
                count += 1
    print(count, "separated pairs")


special_tests()
finite_projections()
sparse_test()
