"""Independent finite tests for box.md. Use Python >=3.10 without -O."""

import sys
from itertools import permutations, product

if not __debug__ or sys.version_info < (3, 10):
    raise SystemExit("Use Python >=3.10 without -O or -OO")


def increasing(ranks, labels):
    return all(ranks[x] < ranks[y] for x, y in zip(labels, labels[1:]))


def check_six():
    # A set bit in the area mask denotes a label (numbered here from zero).
    # Run 1 requires H marked at every point it uses.
    # Run 2 requires L marked at every point it uses.
    paths = []
    for a in range(6):
        for d in range(-5, 6):
            if d and 0 <= a + 3*d < 6:
                labels = [a + i*d for i in range(4)]
                for b in range(5):
                    paths.append((labels[:b], labels[b:]))
    assert len(paths) == 30
    orders = list(permutations(range(6)))
    masks = []
    for r in orders:
        masks.append(tuple(sum(1 << j for j, p in enumerate(paths)
                               if increasing(r, p[side])) for side in range(2)))
    marks = [tuple(sum(1 << i for i in run) for run in p) for p in paths]
    candidates = valid = marked = 0
    witnesses = [0]*8
    for i, L in enumerate(orders):
        for j, H in enumerate(orders):
            candidates += 1
            applicable = masks[i][0] & masks[j][1]
            need_H = need_L = 0
            while applicable:
                bit = applicable & -applicable
                a, b = marks[bit.bit_length()-1]
                need_H |= a
                need_L |= b
                if need_H & need_L:
                    break
                applicable -= bit
            if need_H & need_L:
                continue
            valid += 1
            marked += 2**(6 - (need_H | need_L).bit_count())
            k = 0
            for order, start, d in product((L,H), (1,2), (1,-1)):
                path = [start, start+1, start+2][::d]
                witnesses[k] += int(increasing(order, path))
                k += 1
    print("Pairs of orders =", candidates)
    print("Pairs admitting marks =", valid)
    print("Compatible marked pairs =", marked)
    print("L then H counts for 234,432,345,543 =", witnesses)
    assert (candidates, valid, marked) == (518400, 27904, 1210050)
    assert witnesses == [0,910,910,0,910,0,0,910]


def check_arrows():
    arrows = covers = routes = 0
    for p in (0,1):
        for w in (p,p+2):
            P = set(range(p,8,2))
            W = {w,w+4}
            X = P-W
            destinations = {}
            for r in P:
                destinations[r] = set()
                for b in range(8):
                    if b in P and not (r in W and b in X):
                        continue
                    s = (3*r-2*b) % 8
                    destinations[r].add(s)
                    arrows += 1
                    for x in range(r-8*17,r+8*18,8):
                        image = {3*x-2*(b-4*i) for i in range(3)}
                        assert all(z % 8 == s for z in image)
                        assert image == set(range(3*x-2*b,3*(x+8)-2*b,8))
                        covers += 1
                expected = (X | (W-{r})) if r in W else W
                assert destinations[r] == expected
            for r in P:
                for s in P:
                    assert any(s in destinations[t] for t in destinations[r])
                    routes += 1
    print("Residue arrows with anchors mod 8 =", arrows)
    print("Three-cell covers =", covers)
    print("Ordered class pairs reachable in two steps =", routes)


def check_masses():
    # Test the strict threshold with a small rational mesh.
    count = 0
    for den in range(7,22):
        for a in product(range(den//6+1, den-den//6), repeat=4):
            if 2*max(a) >= den:
                assert sum(a) > den
            count += 1
    assert 3+1+1+1 == 6  # Equality at 1/6 would not suffice.
    print("Rational quadruples in the open mass range =", count)


if __name__ == "__main__":
    check_six()
    check_arrows()
    check_masses()
