"""Verify the comparison table in relocation.md. Python 3.10+ without -O."""
from itertools import combinations, product
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Enable assertions.")

# Read the displayed rows, including the claimed conclusion in each row.
content = Path(__file__).with_name('relocation.md').read_text(encoding="utf-8")
rows = []
for line in content.splitlines():
    if re.match(r'^\| \d+ \|', line):
        no, a, b, c, d, i, u, v = map(int, re.findall(r'-?\d+', line))
        assert no == len(rows)+1 and 1 <= i <= 3
        assert b-a == c-b == d-c != 0
        sites = (a,b,c,d)
        assert (u,v) == (sites[i],sites[i-1])
        rows.append((sites, i-1, (u,v)))
assert len(rows) == 18

P = {2,6,11,12,16,18,19,20}
G = {-7,-6,-4,-2}
X = {-312,-244,-204,-196,-164,-140,-110}
Y = {24,28,36,44,50,52,56,58,76,79,86,94,95,120,156,228}
splits = [(1,0),(2,0),(4,0),(4,2),(8,4),(16,12),(64,52)]
labels = sorted({x for sites,_,_ in rows for x in sites})
assert set(labels) >= P | G | X | Y
assert min(labels) == -312 and max(labels) == 228


def verify_table():
    edges = {(a,b) for a in P for b in G}
    edges.update((a,b) for a in G for b in Y)
    within = []
    for group in (P,G,X,Y):
        for a,b in combinations(sorted(group), 2):
            q = (a-b) & (b-a)
            if (q, a%q) not in splits:
                continue
            if (a//q % 2 == 1) != (group in (P,X)):
                a,b = b,a
            edges.add((a,b))
            within.append((a,b,q,group in (P,X)))
    def closure():
        for z in labels:
            pred = [a for a in labels if (a,z) in edges]
            succ = [a for a in labels if (z,a) in edges]
            edges.update((x,y) for x in pred for y in succ)
    for sites,i,conclusion in rows:
        closure()
        for j in range(3):
            if j != i:
                assert (sites[j],sites[j+1]) in edges, (sites,j)
        edges.add(conclusion)
    closure()
    assert (-84,-140) in edges and (-140,-84) in edges
    print("Rows, distinct labels, prescribed labels, contradiction at -84 and -140:",
          len(rows),len(labels),len(P|G|X|Y))
    return within


def affine_tests(within):
    trees = count = 0
    for bits in product((0, 1), repeat=len(splits)):
        # For each parent the value is its designated next bit.
        B = {}
        z, v = 0, 1
        def ok(m,r):
            return ((z+v*(r+m))//m)%2 == B[m,(z+v*r)%m]
        for (m,r),bit in zip(splits,bits):
            key = (m,(z+v*r)%m)
            assert key not in B
            B[key] = bit
            if not ok(m,r):
                if (m,r) == (4,2):
                    v += 2
                else:
                    z += m
        assert all(ok(*pair) for pair in splits)
        for a,b,m,negative in within:
            x,y = z+v*a,z+v*b
            assert (x-y)&(y-x) == m
            assert (x//m % 2 == B[m,x%m]) == negative
            count += 1
        trees += 1
    print("Adaptive answer sequences, checked comparisons after substitution:",trees,count)
    for x in (0,10):
        for t in (470,474):
            # All coordinates scaled by 10000.
            assert all(0 <= x+t*n <= 10000 for n in P)
            assert all(-10000 <= 3*(x+t*n) < 0 for n in G)
            assert all(-400000 <= x+t*n < -50000 for n in X)
            assert all(10000 < x+t*n <= 400000 for n in Y)
            assert all(930 <= abs(x+t*n) <= 150000 for n in labels)
    print("Parameter rectangle: all four vertices checked exactly")


if __name__ == '__main__':
    affine_tests(verify_table())
