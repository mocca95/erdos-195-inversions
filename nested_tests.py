"""Finite controls for nested.tex. Standard library only. Run make nested-tests."""
from fractions import Fraction
from pathlib import Path
import gzip
import subprocess
import sys
import tempfile


def require(ok, *message):
    if not ok:
        raise ValueError(message)


def corrupted():
    rows = gzip.decompress(Path("nested.rup.gz").read_bytes()).splitlines(keepends=True)
    tests = {
        "unit": (0, b"1 -1 0\n"),
        "fake axiom": (1, b"2 1 1 1 0\n"),
        "self hint": (27938, b"27939 0 27939 0\n"),
        "empty axiom": (3, b"4 0\n"),
        "missing conflict": (27938, b"27939 0 1 0\n"),
        "truncated": (-1, b""),
        "extra": (-1, rows[-1]+b"58687 1 0\n"),
    }
    with tempfile.TemporaryDirectory() as work:
        path = Path(work) / "negative.gz"
        for name, (i, rep) in tests.items():
            orig, rows[i] = rows[i], rep
            data = b"".join(rows)
            rows[i] = orig
            path.write_bytes(gzip.compress(data, compresslevel=1))
            for cmd, inp in (([sys.executable, "-B", "-O", "nested_verify.py", str(path)], None),
                             (["build/nested_resolve"], data)):
                result = subprocess.run(cmd, input=inp, capture_output=True)
                require(result.returncode == 1, name, cmd, result.stdout, result.stderr)
            print("rejected by both:", name)


def margins():
    # Work in units of 1/3780 to include endpoints exactly.
    scale = 3780
    cases = [0, 0]
    for s in list(range(1, 180)) + [1024, 2017, 5000]:
        for R in range(s+1, (28*s+2)//3):
            large = R >= 4*s
            if large:
                lo, hi = R*scale//28, min(R*scale//27, s*scale//3)
            else:
                lo = max(s*scale//3, R*scale//5)
                hi = min(s*scale, R*scale//3)
            w = hi-lo
            D = min((R-s)*scale, (28*s-3*R)*scale//3)
            require(756*w >= D and 2*lo >= w > 0)
            qmin = (4*lo+w)//(4*scale)+1
            qmax = (4*hi-w-1)//(4*scale)
            zmax = (w-1)//(4*scale)
            require((qmax-qmin+2)*2*scale >= w and (2*zmax+2)*2*scale >= w)
            if qmin <= qmax:
                require(qmin > 2*zmax)
                if large:
                    require(zmax+3*qmax < s < 7*qmin-zmax and
                            zmax+27*qmax < R < 28*qmin-zmax and zmax+108*qmax < 4*R)
                else:
                    require(zmax+qmax < s < 3*qmin-zmax and
                            zmax+3*qmax < R < 5*qmin-zmax and zmax+5*qmax < 4*R)
            cases[large] += 1
    print("radius pairs tested in the two regimes:", *cases)
    total = 0
    for s in range(4, 500):
        seen = set()
        R = 3*s//2
        for sign in (-1, 1):
            for m in range(s+1, R+1):
                c = sign*m
                a = c % 2
                b, d = (c+a)//2, (3*c-a)//2
                require(s <= 2*abs(b) <= 2*s and abs(d) > R and d not in seen)
                require(b-a == c-b == d-c)
                seen.add(d)
                total += 1
    print("nearby-radius extensions tested:", total)


def sample_order(n):
    # f(x)=x for positive x. Raise every key to the same power q.
    bits = n.bit_length()
    q = 1 << bits

    def key(x):
        if not x:
            return 0
        m = x if x > 0 else -x-1
        u = int(format(m, f"0{bits}b")[::-1], 2)
        if x < 0:
            u = q-u
        return abs(x)**(q+u)
    return sorted(range(-n,n+1), key=lambda x:(key(x),x))


def triple_four(n, order):
    rank = {x:i for i,x in enumerate(order)}
    triples = fours = 0
    for d in range(1, n+1):
        for x in range(-n,n+1-2*d):
            if rank[x] < rank[x+d] < rank[x+2*d]:
                triples += 1
                if x+3*d <= n and rank[x+2*d] < rank[x+3*d]:
                    fours += 1
            if rank[x] > rank[x+d] > rank[x+2*d]:
                triples += 1
                if x-d >= -n and rank[x-d] > rank[x]:
                    fours += 1
    return triples, fours


def discrepancy(n, order):
    # Maximal discrepancy from uniform area on the n-by-n grid.
    prefix = [0]*(n+1)
    worst = 0
    for i,x in enumerate(order, 1):
        prefix[x] = 1
        mass = 0
        for j in range(1, n+1):
            mass += prefix[j]
            worst = max(worst, abs(n*mass-i*j))
    return Fraction(worst, n**2)


def illustration():
    print("n triples fours positive_grid_discrepancy negative_grid_discrepancy")
    for n in (16,32,64,128,256,512,1024):
        order = sample_order(n)
        pos = [x for x in order if x > 0]
        neg = [-x for x in order if x < 0]
        print(n, *triple_four(n,order), discrepancy(n,pos), discrepancy(n,neg))


if __name__ == "__main__":
    margins()
    illustration()
    corrupted()
