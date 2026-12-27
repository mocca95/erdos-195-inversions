"""Finite consistency checks for the graph, affine tests and Fourier identities in uniform.tex.

Independent of the asymptotic proofs. Python 3.10+ and the standard library.
"""
from cmath import exp, pi
from fractions import Fraction
from itertools import combinations
from math import lcm
from random import Random


def linear_solution(rows, n):
    """Select independent columns, zero free variables and solve exactly."""
    a = [list(map(Fraction, r)) for r in rows]
    pivots = []
    for col in range(n):
        pos = len(pivots)
        nz = next((i for i in range(pos, len(a)) if a[i][col]), None)
        if nz is None:
            continue
        a[pos], a[nz] = a[nz], a[pos]
        a[pos] = [v / a[pos][col] for v in a[pos]]
        for k in range(len(a)):
            if k != pos and a[k][col]:
                a[k] = [v - a[k][col]*z for v, z in zip(a[k], a[pos])]
        pivots.append(col)
    q = [Fraction(0)]*n
    for i, col in enumerate(pivots):
        q[col] = a[i][-1]
    assert all(sum(a*b for a, b in zip(row, q)) == row[-1] for row in rows)
    assert max(map(abs, q)) <= 2**len(pivots)
    return q


def gadget_test():
    trials = triples = children = 0
    rng = Random(2701)
    for m in range(4, 17):
        for trial in range(60):
            a = 2**m + rng.randint(1, 200)
            pool = set(range(a, a+3)) | {2*a+1}
            while len(pool) < m:
                z = rng.choice(sorted(pool))
                pool.add(rng.choice((z+1, 2*z, 2*z+1, a+rng.randrange(m))))
            x = sorted(pool)
            tests, rules = [], []
            for i, j in combinations(range(m), 2):
                if 2*x[j]-x[i] in pool:
                    tests.append((i, j, x.index(2*x[j]-x[i])))
                if x[j] - 2*x[i] in (0, 1):
                    rules.append((i, j))
            rows = []
            for i, j, k in tests:
                row = [0]*(m+1)
                row[i], row[j], row[k] = -1, 2, -1
                rows.append(row)
            for i, j in rules:
                row = [0]*(m+1)
                row[i], row[j], row[-1] = 2, -1, 2*x[i] - x[j]
                rows.append(row)
            q = linear_solution(rows, m)
            scale = lcm(*(v.denominator for v in q))
            y = [int((x[i]-q[i])*scale) for i in range(m)]
            assert min(y) > 0
            bits = max(x+y).bit_length()
            def key(i):
                return tuple((v>>k)&1 for v in (y[i], x[i]) for k in range(bits))
            for i, j, k in tests:
                assert not (key(i) < key(j) < key(k) or key(i) > key(j) > key(k))
            for i, j in rules:
                assert key(j) < key(i)
            trials += 1
            triples += len(tests)
            children += len(rules)
    print("Gadgets", trials, "triples", triples, "child comparisons", children)


def path_test():
    rng = Random(2702)
    checks = paths = 0
    for s in (1, 2, 4, 7, 16, 25):
        n = s*50
        for trial in range(8):
            # Descending order perturbed locally, plus fractional weights.
            ranks = [-i + rng.randrange(3*s) for i in range(n)]
            a = [{j: rng.randint(1,4)/4 for j in range(i+s, min(n,i+2*s+1))
                  if (ranks[j], j) < (ranks[i], i)} for i in range(n)]
            d = [sum(row.values()) for row in a]
            b = [0.]*n
            for row in a:
                for j, v in row.items():
                    b[j] += v
            mass = sum(d)
            err = sum(abs(x-y) for x, y in zip(d, b))/mass
            init = [v/mass for v in d]
            pi_x = init
            for step in range(1, 9):
                next_p = [0.]*n
                for i, row in enumerate(a):
                    if d[i]:
                        for j, v in row.items():
                            next_p[j] += v*pi_x[i]/d[i]
                    else:
                        next_p[i] += pi_x[i]
                assert abs(sum(next_p)-1)<1e-10
                assert sum(abs(x-y) for x,y in zip(next_p,init)) <= step*err+1e-10
                assert sum(p for p,r in zip(next_p,d) if not r) <= step*err+1e-10
                pi_x = next_p
                checks += 1
            for i, row in enumerate(a):
                mids = {}
                for j in row:
                    for k in a[j]:
                        mids.setdefault(k, []).append(j)
                        paths += 1
                assert len(mids) <= 3*s
                assert all(max(v)-min(v)<=s for v in mids.values())
    print("Markov steps", checks, "two-step paths", paths)


def fourier_test():
    rng = Random(2703)
    count = 0
    for n in (11, 13, 17):
        def dft(f):
            return [sum(z*exp(-2j*pi*i*k/n) for i,z in enumerate(f))/n
                    for k in range(n)]
        def randf():
            return [complex(rng.random()-.5, rng.random()-.5) for i in range(n)]
        for trial in range(4):
            f, g, h = randf(), randf(), randf()
            F, G, H = map(dft,(f,g,h))
            for t in range(n):
                # Cauchy step with F suppressed. Frequencies (-3m,m) and 4tm.
                lhs = sum(f[y]*g[(x+t*y)%n]*h[(3*x-t*y)%n]
                          for x in range(n) for y in range(n))/n**2
                rhs = sum(F[(4*t*m)%n]*G[(-3*m)%n]*H[m] for m in range(n))
                assert abs(lhs-rhs)<1e-12
                # Cauchy step with G suppressed. Frequencies (-3m,m) and tm.
                lhs = sum(f[y]*g[(x-t*y)%n]*h[(3*x-4*t*y)%n]
                          for x in range(n) for y in range(n))/n**2
                rhs = sum(F[(t*m)%n]*G[(-3*m)%n]*H[m] for m in range(n))
                assert abs(lhs-rhs)<1e-12
                # Cauchy step with H suppressed. Rescale t by a factor three.
                lhs = sum(f[y]*g[(x+t*y)%n]*h[(x+4*t*y)%n]
                          for x in range(n) for y in range(n))/n**2
                rhs = sum(F[(-3*t*m)%n]*G[(-m)%n]*H[m] for m in range(n))
                assert abs(lhs-rhs)<1e-12
                count += 3
    print("Cyclic Fourier identities", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or PYTHONOPTIMIZE")
    gadget_test()
    path_test()
    fourier_test()
