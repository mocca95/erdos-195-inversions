"""Finite tests for ray.md. No third-party packages."""
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions.")


def b_first(a, b):
    """Binary comparison, preferring the child with next bit zero."""
    bit = (a - b) & (b - a)
    assert bit
    return not (a & bit)


def order(xs, rev=False):
    """Lexicographic low-bit order on a bounded set of integers."""
    k = (max(xs, default=0) - min(xs, default=0)).bit_length()
    return sorted(xs, key=lambda a: tuple((a >> i) & 1 for i in range(k)),
                  reverse=rev)


def special(u, missing):
    a = 5 * u - 1
    sites = (4 * u, u, -2 * u, 0, 5 * u, 10 * u)
    available = set(range(-a, 6 * a + 1)) - missing
    first = order(available & set(range(1, a + 1)))
    second = order(available & set(range(-a, 1)), True)
    prefix = first + second
    later = order({n for n in available if n > a}, True)
    labels = prefix + later
    assert [x for x in labels if x in sites] == list(sites)
    # Exhaust every ordered pair in the prefix, with both next sites in V.
    pos = {x: j for j, x in enumerate(prefix)}
    checked = 0
    for j, b in enumerate(prefix):
        for x in prefix[:j]:
            c = 2 * b - x
            d = 2 * c - b
            if c not in available or d not in available:
                continue
            checked += 1
            if c in pos and pos[c] > j:
                assert d in pos and pos[d] < pos[c]
            if c not in pos and d not in pos:
                assert b_first(x, b)
    for i in range(7):
        # Insert the missing site at each possible cut of the six sites.
        seq = sites[:i] + (-5 * u,) + sites[i:]
        left = (4 * u, u, -2 * u, -5 * u)
        right = (-5 * u, 0, 5 * u, 10 * u)
        assert any(tuple(x for x in seq if x in row) == row
                   for row in (left, right))
    return checked


def ordinary(q, y, old, target, skipped):
    """Check all four-progressions split above leaves in a small stage."""
    assert min(old, default=0) >= 0 and max(old, default=0) < q
    v = set(old)
    by_leaf = order(list(range(q)))
    cutoff = {}
    last = max(3 * max(old, default=0), q)
    for r in by_leaf:
        k = 3 * last + 1
        if r == y % q:
            assert r not in old and y < 0 and y + q > max(old, default=0)
            u = k // (10 * q) + 2
            k = y + q * (10 * u - 1)
            assert k > 3 * last
        cutoff[r] = k
        last = k
    for x in range(target + 1):
        if x <= cutoff[x % q] and x not in skipped:
            v.add(x)
    # Only exterior splits are tested, so internal leaf order is immaterial.
    seq = list(old)
    for r in reversed(by_leaf):
        seq.extend(x for x in sorted(v - set(old)) if x % q == r)
    pos = {x: j for j, x in enumerate(seq)}
    n = 0
    for a in range(target + 1):
        for step in range(-a // 3, (target - a) // 3 + 1):
            if step % q == 0:
                continue
            row = [a + step * i for i in range(4)]
            if min(row) < 0 or skipped.intersection(row):
                continue
            a0, b, c, d = (pos.get(x, len(seq)) for x in row)
            if a0 < b < len(seq):
                n += 1
                if b < c < len(seq):
                    assert d < c
                if c == d == len(seq):
                    assert b_first(row[0], row[1])
    return n


special_pairs = stages = 0
for u in range(1, 49):
    sites = {4 * u, u, -2 * u, 0, 5 * u, 10 * u}
    for r in (None, 0, 1):
        holes = {x for x in range(-5 * u + 1, 30 * u) if x % 3 == r} - sites
        special_pairs += special(u, holes)
print("144 special leaves, ordered pairs checked", special_pairs)
for q, y, skip in product((2, 4, 8), (-1, -2, -3), (set(), {5, 11, 57})):
    if y + q > 0:
        stages += ordinary(q, y, [0], 120, skip)
print("Exterior ordered pairs checked", stages)

support = set()
for i in range(1, 161):
    y = -1 - i % 4
    m = 1 + (i // 4) % 5
    q = 1 << (3 * max(support, default=0) - y + 1).bit_length()
    t = m * q
    sites = {y + j * t for j in (9, 6, 3, 5, 10, 15)}
    assert min(sites) > max(support, default=0)
    assert all(x % m == y % m for x in sites)
    support.update(sites)
print("Disjoint supports", len(support) // 6)


def signed(u, y):
    """The negative gap and both mixed-sign bounds in a special leaf."""
    q = 1 << (4 * abs(y) + 1).bit_length()
    k = y + q * (10 * u - 1)
    gap = {x for x in range(y, -5 * k - 1, -q)}
    assert y in gap and y - q in gap and len(gap) - 1 <= 50 * u
    positives = [y + q * j for j in range(1, 10 * u)]
    assert min(positives) > 0 and max(positives) == k
    hits = 0
    for a in positives:
        for b in positives:
            c = 2 * b - a
            d = 2 * c - b
            if c < 0:
                assert c in gap
                hits += 1
            if c in positives and d < 0:
                assert d in gap
                hits += 1
    return hits


print("Mixed-sign exclusions", sum(signed(m, y)
      for m in range(1, 18) for y in (-1, -20, -199, -888)))
