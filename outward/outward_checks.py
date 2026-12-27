"""Finite checks for the outward triple argument. Use Python 3.10+ without -O.

The separate [2,50] certificate is verified by ../certify.py.
"""
from itertools import combinations, permutations, product
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")


def arithmetic(seq):
    return seq[1] != seq[0] and all(a + c == 2*b for a, b, c in zip(seq, seq[1:], seq[2:]))


def anchors():
    comparisons = fours = 0
    for flip in (False, True):
        # Coordinates 0 through 51, in the two spatial orientations.
        word = 'EE' + 'F'*50 if flip else 'E'*50 + 'FF'
        coord = (lambda u: 1 + u) if flip else (lambda u: 50 - u)
        for u in range(2, 51):
            for i in (0, 1):
                child = 2*u+i
                if child > 50:
                    continue
                seq = (coord(child), coord(u), coord(-i))
                if flip:
                    seq = seq[::-1]
                assert arithmetic(seq) and seq[0] < seq[1]
                assert ''.join(word[j] for j in seq) == ('EFF' if flip else 'EEF')
                comparisons += 1
        for a in range(2, 51):
            for d in range(1, (50-a)//3 + 1):
                for sign in (-1, 1):
                    seq = tuple(coord(a+i*d) for i in range(4))
                    if sign < 0:
                        seq = seq[::-1]
                    if not flip:
                        seq = seq[::-1]  # back to original time
                    assert arithmetic(seq) and seq[1] - seq[0] == sign*d
                    assert len({word[j] for j in seq}) == 1
                    fours += 1
    print("Two word orientations,", comparisons, "child comparisons,", fours, "signed fours")


def five_terms():
    n = 8
    lines = [tuple(a+i*d for i in range(5)) for d in range(1, n)
             for a in range(n-4*d)]
    trials = 0
    for rank in permutations(range(n)):
        for t in range(5, n+1):
            # A threshold on the extra weight leaves an arbitrary subset of E.
            active = {j for j in range(n) if rank[j] < t and (j+t+rank[0]) % 7}
            witnesses = {}
            total = decreasing = 0
            for line in lines:
                if not active.issuperset(line):
                    continue
                total += 1
                a,b,c,d,e = line
                if rank[a] > rank[b] > rank[c] > rank[d]:
                    decreasing += 1
                    continue
                x,y = next((x,y) for x,y in zip(line[:3],line[1:4]) if rank[x]<rank[y])
                assert x < y and rank[x] < rank[y] < t and 2*y-x in active
                witnesses[x,y] = witnesses.get((x,y),0)+1
            assert all(v <= 3 for v in witnesses.values())
            assert total <= decreasing + 3*len(witnesses)
            trials += 1
    print("Five-site counting tests on orders and cuts", trials)


def gaps():
    total = 0
    for a,b,c in combinations(range(101, 130),3):
        # Work in units of a quarter to put p and q strictly inside the gaps.
        a,b,c = 4*a,4*b,4*c
        p,q = a+1,c-1
        seq = (2*p-q, p, q, 2*q-p)
        assert arithmetic(seq)
        assert 0 < seq[0] < a < p < b < q < c < seq[-1] < 4*300
        total += 1
    print("Gap triples separated by an arithmetic progression", total)


def terminal_error():
    tests = 0
    for depth in (1,2,3):
        q = 2**depth
        for bits in product((0,1), repeat=q-1):
            def priority(x):
                return tuple((x >> j & 1) ^ bits[2**j-1 + x % 2**j] for j in range(depth))
            rows = sorted(range(5*q), key=lambda x: (priority(x), x//q))
            for t in range(5*q+1):
                counts = [sum(n%q == r for n in rows[:t]) for r in range(q)]
                assert sum(0 < a < 5 for a in counts) <= 1
                assert 2*sum(min(a,5-a) for a in counts) <= 5
                tests += 1
    print("Binary leaf tests at cuts", tests)


def stop():
    rng = Random(195)
    stops = 0
    for n in (64,128,256):
        num = list(range(1,n+1))
        rev = sorted(num, key=lambda x: tuple((x >> j)&1 for j in range(n.bit_length())))
        orders = [num, num[::-1], rev, rev[::-1]]
        orders.extend(rng.sample(num,n) for _ in range(20))
        for order in orders:
            for m in (5,8,15,16,31,32,49):
                goal = (m+1)//2
                visited = set()
                counts = {}
                for site in order:
                    visited.add(site)
                    attaining = []
                    # For 2**h >= n the count is at most one.
                    for h in range((n-1).bit_length()):
                        q = 2**h
                        a = (site-1)%q+1
                        if site < a+q*m:
                            counts[a,h] = counts.get((a,h),0)+1
                            if counts[a,h] == goal:
                                attaining.append((a,h))
                    if attaining:
                        break
                assert 1 <= len(attaining) and max(counts.values()) == goal
                for a,h in attaining:
                    q = 2**h
                    parent = list(range(a,a+m*q,q))
                    assert len(visited.intersection(parent)) == goal
                    for i in (0,1):
                        child = list(range(a+i*q,a+i*q+2*m*q,2*q))
                        assert child[:len(parent[i::2])] == parent[i::2]
                        assert len(visited.intersection(child)) <= goal
                stops += 1
    print("First half-filled windows, stopping times checked", stops)


if __name__ == "__main__":
    anchors()
    five_terms()
    gaps()
    terminal_error()
    stop()


def bounded_anchors():
    for m in range(9):
        q = 2**m
        pairs = set()
        for a,z in product(range(q),repeat=2):
            b,c = 2*a-z, 3*a-2*z
            assert c % q == (2*(b % q)-a) % q
            pairs.add((a,b%q))
        assert len(pairs)==q*q
    print("Dyadic anchor maps verified through modulus", q)
    for n in (8,24,64,128,256,512,768):
        def bits(x):
            return tuple(x>>i & 1 for i in range(n.bit_length()))
        h = n//2
        order = sorted(range(1,h+1),key=bits)+sorted(range(h+1,n+1),key=bits,reverse=True)
        rank = {x:i+1 for i,x in enumerate(order)}
        assert rank[1]==n//4+1
        for mask in range(4):
            assert sum((rank[x]<=h)!=bool(mask & (1<<(x%2))) for x in order)==h
        count = 0
        for d in range(1,h+1):
            for a in range(1,n-2*d+1):
                u,v,w = (rank[a+j*d] for j in range(3))
                assert not u>v>w
                if u<v<w:
                    count += 1
                    assert a+3*d>n or rank[a+3*d]<w
                if n < 8*a and 6*a < n and n < 5*d and 4*d < n and not a%2 and d%2:
                    assert u<v<w
        print("Two halves, N and outward count", n, count)


if __name__ == "__main__":
    bounded_anchors()
