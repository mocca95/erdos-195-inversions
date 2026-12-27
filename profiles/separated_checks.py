"""Finite checks for separated.md. Python 3.10+ without optimization."""
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions.")


def cuts():
    # In leaf order enumerate all early and late sizes, allowing empty
    # branches and from 0 to 2 deletions per leaf. No labels are compared
    # within a leaf. A cut C must see both bits on regular labels of each
    # leaf. Its discrepancy with D on them must use at most one leaf.
    cases = admissible = maximum = 0
    for m, size in ((2, 6), (4, 3), (8, 2)):
        possibilities = [(l, size-l-e) for e in range(min(2, size-2)+1)
                         for l in range(size-e+1)]
        for sizes in product(possibilities, repeat=m):
            cases += 1
            L = [i for i in range(m) for _ in range(sizes[i][0])]
            H = [i for i in reversed(range(m)) for _ in range(sizes[i][1])]
            word = L+H
            lo = max(word.index(i) for i in range(m))+1
            hi = min(len(word)-1-word[::-1].index(i) for i in range(m))
            for c in range(lo, hi+1):
                tot = abs(len(L)-c)
                changed = word[min(len(L), c):max(len(L), c)]
                assert len(set(changed)) <= 1 and tot < size
                maximum = max(maximum, tot)
                admissible += 1
    print("Leaf sizes, admissible comparisons, maximum regular difference:",
          cases, admissible, maximum)


def margins():
    # At the changed vertical site, compare the two relative deficits
    # with the total deficit used in Section 3. Also check the independent
    # Bernoulli event estimates at the corners of the probability box.
    mass_count = event_count = 0
    for j in range(9, 74):
        d = Fraction(1, j)
        tau, rho = d/20, d**3/100
        assert min(d-2*rho, tau/2-8*rho, (d-2*rho)**3-2*rho) > 0
        for i in range(1, j):
            a = Fraction(i, j)
            for x, y in product((0, rho, 2*rho), repeat=2):
                assert a*x+(1-a)*y <= 2*rho
                mass_count += 1
    for j in range(1, 50):
        d = Fraction(j, 100)
        for a, b, c in product((d, 1-d), repeat=3):
            mixed = a*(1-b)*(1-c)+(1-a)*b*c
            gap = lambda u, v: u*(1-v)+v*(1-u)
            assert gap(a,b)+gap(a,c)-gap(b,c) == 2*mixed
            for event in (mixed, a*(1-b), (1-a)*b):
                assert Fraction(976, 1000)*event > d**3
                event_count += 1
    print("Vertical deficits, probability margins:", mass_count, event_count)


if __name__ == "__main__":
    cuts()
    margins()
