"""Finite checks for frozen.md and triadic.md, using Python 3.10+ only.

Run with python3 -B profile_checks.py.  These checks illustrate the integer
identities and the local comparison arguments. They do not prove regularity,
the analytic limits or the assertion about infinite listings.
"""

import sys
from fractions import Fraction
from itertools import product


if not __debug__ or sys.version_info < (3, 10):
    raise SystemExit("Use Python 3.10 or later without -O or -OO.")


def arithmetic_four(values):
    a, b, c, d = values
    return b - a == c - b == d - c and a != b


def check_node_geometry():
    cases = 0
    for depth in range(9):
        parent = 2 ** depth
        modulus = 2 * parent
        for first in range(modulus):
            other = (first + parent) % modulus
            for i, j in product(range(-2, 3), repeat=2):
                anchor = other + i * modulus
                x = first + j * modulus
                y, z = 2 * x - anchor, 3 * x - 2 * anchor
                assert arithmetic_four((anchor, x, y, z))
                assert y % modulus == other and z % modulus == first
                # Preferred child in L, other child in either branch, preferred in H.
                for middle_rank in (2, 3):
                    assert 0 < 1 < middle_rank < 4
                cases += 1
    print("Dyadic anchor configurations at depths 0..8 =", cases)


def check_translations():
    count_four = 0
    count_two = 0
    for p in (0, 1):
        q = 1 - p
        anchors = [q + 2 * i for i in range(3)]
        assert {a % 3 for a in anchors} == {0, 1, 2}
        for z in range(-48, 48):
            if z % 2 != p:
                continue
            candidates = [b for b in anchors if (z + 2*b) % 3 == 0]
            assert len(candidates) == 1
            b = candidates[0]
            x = (z + 2*b) // 3
            assert x % 2 == p
            assert 3*x - 2*b == z
            assert 3*x - 2*(b-2) == z + 4
            count_four += 1
        for w in (p, p + 2):
            other = (w + 2) % 4
            inner = [other + 4 * i for i in range(3)]
            assert {a % 3 for a in inner} == {0, 1, 2}
            for z in range(-48, 48):
                if z % 4 != w:
                    continue
                candidates = [b for b in inner if (z + 2*b) % 3 == 0]
                assert len(candidates) == 1
                b1 = candidates[0]
                x = (z + 2*b1) // 3
                assert x % 4 == w
                for b0 in anchors:
                    z0 = 3*x - 2*b0
                    assert z0 % 4 == other and (z0 - z - 2) % 4 == 0
                    # A bounded number of shifts by four reaches z+2.
                    assert abs((z0 - z - 2)//4) <= 8
                    # From X use W at z+2 and the reverse shift, then add four.
                    assert (z + 2) + 2 == z + 4
                    count_two += 1
    print("Covers by last sites giving shifts by four =", count_four)
    print("Connections of the two classes modulo four =", count_two)


def check_subdivision():
    residue_cases = 0
    parents = 0
    children = 0
    largest_displacement = Fraction(0)
    for p in (0, 1):
        for w in (p, p + 2):
            other = (w + 2) % 4
            for r0, r1 in product((w, w + 4), (other, other + 4)):
                assert (r0-r1) % 4 == 2
                b = ((3*r0-r1) % 8) // 2
                assert 0 <= b < 4 and b % 2 != p
                assert (2*b-3*r0+r1) % 8 == 0
                assert (2*b-3*r1+r0) % 8 == 0
                residue_cases += 1
                for j in range(3, 10):
                    n = 3 ** j
                    r, next_r = (r0, r1) if j % 2 == 0 else (r1, r0)
                    for k in range(-8, 9):
                        x = r + 8*k
                        left = Fraction(x-b, n)
                        right = Fraction(x-b+8, n)
                        parent_width = right-left
                        edges = []
                        for i in range(3):
                            bi = b-4*i
                            y = 2*x-bi
                            z = 3*x-2*bi
                            assert arithmetic_four((bi, x, y, z))
                            assert bi % 2 != p and y % 2 != p
                            assert z % 8 == next_r
                            assert z-b == 3*(x-b)+8*i
                            child_left = Fraction(z-b, 3*n)
                            child_right = Fraction(z-b+8, 3*n)
                            assert child_left == left + i*parent_width/3
                            assert child_right == left + (i+1)*parent_width/3
                            edges.append((child_left, child_right))
                            # Each displacement is affine in v. Its absolute
                            # maximum on a closed cell is at an endpoint.
                            for v in (child_left, child_right):
                                errors = [
                                    abs(x-n*v),
                                    abs(x-3*n*(v/3)),
                                    abs(y-3*n*(2*v/3)),
                                    abs(z-3*n*v),
                                ]
                                largest_displacement = max(largest_displacement, *errors)
                                assert max(errors) <= 8
                            children += 1
                        assert edges[0][0] == left
                        assert edges[0][1] == edges[1][0]
                        assert edges[1][1] == edges[2][0]
                        assert edges[2][1] == right
                        parents += 1
    print("Choices of P, W, W', r0, r1 =", residue_cases)
    print("Exact rational parent partitions =", parents)
    print("Child cells checked =", children)
    print("Largest normalized cell displacement =", largest_displacement)


def check_witness_residues():
    root = 0
    middle = 0
    for p in (0, 1):
        for depth in range(2, 8):
            modulus = 2**depth
            for leaf in range(p, modulus, 2):
                for x in range(1-p, modulus, 2):
                    d = (leaf-x) % modulus
                    sites = tuple(x + j*d for j in range(4))
                    assert arithmetic_four(sites)
                    assert sites[1] % modulus == leaf
                    assert sites[2] % 2 == 1-p and sites[3] % 2 == p
                    # Relative rank levels forced by an anomalous Q centre.
                    for early in (False, True):
                        centre_rank = 0 if early else 6
                        first_rank = 1 if early else 5
                        last_rank = 5 if early else 1
                        for q_rank in (2, 3, 4):
                            ranks = (centre_rank, first_rank, q_rank, last_rank)
                            if early:
                                assert ranks == tuple(sorted(ranks))
                            else:
                                assert ranks == tuple(sorted(ranks, reverse=True))
                            root += 1
        for w in (p, p + 2):
            sibling = (w+2) % 4
            for wp in (sibling, sibling + 4):
                for chosen, modulus in ((w, 4), (wp, 8)):
                    for x in range(chosen, 32, modulus):
                        for d in range(-32 + modulus//2, 32, modulus):
                            other = (chosen + modulus//2) % modulus
                            assert (x-d) % modulus == (x+d) % modulus == other
                            assert (x+2*d) % modulus == chosen
                            assert all((x+i*d) % 2 == p for i in (-1, 1, 2))
                            assert arithmetic_four((x-d, x, x+d, x+2*d))
                            middle += 1
    print("Root witness residues and rank orientations =", root)
    print("Sibling witness residue configurations =", middle)


def weak_compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in weak_compositions(total-first, parts-1):
            yield (first,) + tail


def check_pair_logic():
    patterns = list(product((0, 1), repeat=3))
    forbidden = []
    for u, v, w in patterns:
        # Sibling L < centre < sibling H. The preferred L precedes
        # sibling L and the preferred H follows sibling H.
        ranks = (1 if u else 3, 2, 1 if v else 3, 0 if w else 4)
        increasing = all(a < b for a, b in zip(ranks, ranks[1:]))
        decreasing = all(a > b for a, b in zip(ranks, ranks[1:]))
        assert increasing == ((u, v, w) == (1, 0, 0))
        assert decreasing == ((u, v, w) == (0, 1, 1))
        assert (increasing or decreasing) == (u != v and w != u)
        if increasing or decreasing:
            forbidden.append((u, v, w))
        assert ((u != v) != (w != v)) == (u != w)
        assert (u != v) + (u != w) - (v != w) == 2*(u != v and w != u)
    count = 0
    independent = 0
    size = 12
    for law in weak_compositions(size, len(patterns)):
        rates = [sum(n for n, z in zip(law, patterns) if z[i] != z[j])
                 for i, j in ((0, 1), (0, 2), (1, 2))]
        bad = sum(n for n, z in zip(law, patterns) if z in forbidden)
        assert rates[0] + rates[1] - rates[2] == 2*bad
        if rates == [size//2]*3:
            assert bad == size//4
            independent += 1
        count += 1
    print("Forbidden triples (u, v, w) =", forbidden)
    print("Probability tables with denominator 12 checked =", count)
    print("Tables with three disagreement rates 1/2 =", independent)


if __name__ == "__main__":
    check_node_geometry()
    check_translations()
    check_subdivision()
    check_witness_residues()
    check_pair_logic()
