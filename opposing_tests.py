"""Finite tests of Section 10 of centre.tex, Python 3 and NumPy, integer comparisons only."""
from fractions import Fraction
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")


def audit(sign, h, k, K, delta, magnitudes, verbose=False):
    m = 1 << K
    M = 6 * m * h
    assert sign in (1, -1) and K >= k >= 1
    assert 4 * Fraction(3, 4) ** (m >> k) <= delta / 2
    b = sign * np.array(magnitudes, dtype=np.int64)
    n = len(b)
    assert np.min(sign * b) > M and len(np.unique(b)) == n
    assert max(np.bincount(b % (1 << k))) <= (1 - delta) * n
    # The prefix consists of the h representatives per residue followed by b.
    # c,d are always farther away than M in this test, so only b matter.
    present = np.zeros(3 * max(magnitudes) + M * 2 + 1, dtype=bool)
    present[sign * b] = True
    scores = np.zeros((2 * m, 2, M + 1), dtype=np.int64)
    indices = np.arange(n)
    hits = 0

    def requests(a):
        c = 2 * b - a
        d = 3 * b - 2 * a
        assert np.all(sign * c > M) and np.all(sign * d > sign * c)
        active = ~(present[sign * c] | present[sign * d])
        q = (b - a) & (a - b)
        mask = active & (q < m)
        nodes = q + a % q
        branches = (a & q) != 0
        return c, d, nodes, branches, mask

    for u in range(1, M + 1):
        a = sign * u
        c, d, nodes, branches, mask = requests(a)
        hits += int(np.sum(present[sign * d]))
        code = 2 * nodes[mask] + branches[mask]
        scores[:, :, u] = np.bincount(code, minlength=4 * m).reshape(2 * m, 2)
    e = np.partition(scores, -h, axis=2)[:, :, -h]
    node = int(np.argmax(np.min(e, axis=1)))
    F = int(min(e[node]))
    E = delta * n / (12 * m)
    assert F >= E
    # Recreate the order that minimizes the worse orientation node by node.
    prefs = np.argmin(e, axis=1)
    classes = [0]
    for j in range(K):
        q = 1 << j
        classes = [int(x + q * (i ^ prefs[q + x])) for x in classes for i in (0, 1)]
    for t in (0, max(magnitudes) // 6, max(magnitudes) // 3, max(magnitudes) // 2):
        N = np.bincount(b[sign * b > M + t] % m, minlength=m)[classes]
        N2 = np.bincount(b[sign * b > M + 2 * t] % m, minlength=m)[classes]
        for j in range(1, m):
            assert 3 * min(N2[:j]) >= 4 * N[j] - 6 * F
    anchors = []
    for side in (0, 1):
        for u in np.argsort(scores[node, side], kind="stable")[-h:]:
            a = int(sign * u)
            c, d, nodes, branches, mask = requests(a)
            selected = indices[mask & (nodes == node) & (branches == side)]
            assert len(selected) >= E
            assert len(np.unique(np.r_[c[selected], d[selected]])) == 2 * len(selected)
            anchors.append((a, selected))
    assert len({a for a, _ in anchors}) == 2 * h
    for triples in (False, True):
        # Use the observed F instead of E to stress the greedy selection.
        target = F // ((6 if triples else 4) * h)
        used = set()
        for a, selected in anchors:
            got = 0
            for i in selected:
                if got == target:
                    break
                x = int(b[i])
                y, z = 2 * x - a, 3 * x - 2 * a
                vertices = {x, y, z} if triples else {y, z}
                if not used.isdisjoint(vertices):
                    continue
                used.update(vertices)
                got += 1
            assert got == target
        assert len(used) == target * 2 * h * (3 if triples else 2)
    if verbose:
        print(f"sign={sign:+}, n={n}, h={h}, m={m}, E={E}, F={F}, "
              f"node={node}, fourth terms in Q={hits}, "
              f"retained disjoint triples={2*h*target}")
    return hits


def main():
    n = 16384
    T = 4 * n
    # Two distant bands. When the anchors and the new part are each listed
    # in binary order, these prefixes even avoid triples. A triple crossing
    # the cut would require a point near 2T or 6T, or near the anchor band.
    bands = list(range(T, T + n // 2)) + list(range(3 * T, 3 * T + n // 2))
    for sign in (-1, 1):
        assert audit(sign, 2, 1, 5, Fraction(1, 2), bands, True) > 0
    rng = np.random.default_rng(195)
    count = 0
    for sign in (-1, 1):
        for _ in range(8):
            values = list(map(int, rng.choice(np.arange(1000, 9000), 1024, replace=False)))
            audit(sign, 1, 1, 5, Fraction(1, 3), values)
            count += 1
    print(f"random prefixes checked={count}")


if __name__ == "__main__":
    main()
