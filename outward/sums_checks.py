"""Finite checks for sums.md and pivots.md. Python 3.10+ without -O."""
from itertools import product, permutations
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")


def alternating(seq):
    return sum(seq[1::2])-sum(seq[::2])


def reflect(x,seq):
    for a in seq:
        x = 2*a-x
    return x


def telescoping():
    count = 0
    for n in range(2, 14):
        values = [i*i-3*i for i in range(n)]
        for edges in product((False,True),repeat=n-1):
            flags = (False,)+edges+(False,)
            endpoints = [a for i,a in enumerate(values) if flags[i]!=flags[i+1]]
            target = sum((b-a)*t for a,b,t in zip(values,values[1:],edges))
            assert len(endpoints)%2==0 and alternating(endpoints)==target
            assert reflect(7,endpoints)==7+2*target
            count += 1
    print("Subsets of edges",count)


def minors():
    count = 0
    for m in range(2,10):
        row = [-1,1]*m
        for pairs in product((False,True),repeat=m):
            x = [0]*(2*m)
            for i in range(2*m):
                if not pairs[i//2]:
                    continue
                dist = [-v for v in x]
                dist[i] += 1
                assert any(abs(dist[i]*row[j]-dist[j]*row[i])==1
                           for j in range(2*m) if j!=i)
                x = [-v for v in x]
                x[i] += 2
                count += 1
    print("Step forms with a unit minor",count)


def paths():
    rng = Random(195)
    total = 0
    for n in (16,32,64):
        for _ in range(50):
            mids = rng.sample(range(3*n,4*n),8)
            starts = list(range(1,n+1))
            for k in (2,4,6,8):
                sub = mids[:k]
                total_shift = 2*alternating(sub)
                targets = [i+total_shift for i in starts]
                states = [starts]
                for a in sub:
                    states.append([2*a-x for x in states[-1]])
                assert states[-1]==targets
                # Check the injection for paths whose start precedes all
                # pivots and whose endpoint follows all of them.
                labels = set().union(*states) - set(sub)
                early = [a for a in starts if a in labels]
                mid = list(labels - set(early) - set(targets))
                late = list(labels - set(mid) - set(early))
                pos = {v:i for i,v in enumerate(early+sub+mid+late)}
                found = set()
                for j,y in enumerate(targets):
                    if pos[starts[j]]>=pos[sub[0]] or pos[y]<=pos[sub[-1]]:
                        continue
                    i = next(i for i,b in enumerate(sub) if pos[b]<pos[states[i+1][j]])
                    x,b,z = states[i][j],sub[i],states[i+1][j]
                    assert x+z==2*b and pos[x]<pos[b]<pos[z]
                    assert (b,x) not in found
                    found.add((b,x))
                    total += 1
    print("First failed reflections giving distinct triples",total)


def examples():
    # A finite analogue of the sharpness example.
    order = []
    for r,n in [(0,8),(16,64),(128,512)]:
        keys = lambda a:tuple((a>>j)&1 for j in range((2*n).bit_length()))
        order.extend(sorted(range(r+1,2*n+1),key=keys))
        rank = {x:i for i,x in enumerate(order)}
        deg = [sum(rank[x]<rank[b]<rank[2*b-x] for x in range(1,2*b))
               for b in range(r+1,n+1)]
        assert max(deg)<=r
        print("Previous end, radius, maximum triple count",r,n,max(deg))
    # Count the four outer terms for small consecutive time bins.
    histogram = {}
    for row in permutations(range(8)):
        sums = {}
        for a,b,c,d in product(row[:2],row[2:4],row[4:6],row[6:]):
            t = -a+b-c+d
            sums[t] = sums.get(t,0)+1
        assert sum(sums.values())==16 and max(map(abs,sums))<=14
        histogram[max(sums.values())] = histogram.get(max(sums.values()),0)+1
    print("Peak outer multiplicities in all orders of eight",sorted(histogram.items()))


if __name__=="__main__":
    telescoping()
    minors()
    paths()
    examples()


def residues():
    count = 0
    n = 48
    for q in range(2,10):
        for choices in product((False,True),repeat=q//2):
            steps = {a for a in range(1,q) if choices[min(a,q-a)-1]}
            allowed = [set(i for i,yes in enumerate(bits) if yes)
                       for bits in product((False,True),repeat=q)]
            A = max((B for B in allowed if all((x-y)%q not in steps for x,y in product(B,repeat=2))),key=len)
            for radius in (3,7):
                labels = set(range(1,2*n+1))
                first = {x for x in labels if x<=radius or x%q not in A}
                key = lambda a:tuple((a>>j)&1 for j in range((2*n).bit_length()))
                order = sorted(first,key=key)+sorted(labels-first,key=key,reverse=True)
                rank = {x:i for i,x in enumerate(order)}
                for d in range(1,2*n//3+1):
                    for x in range(1,2*n+1-3*d):
                        a,b,c,e = (rank[x+i*d] for i in range(4))
                        assert not (a<b<c<e or a>b>c>e)
                for b in range(radius+1,n+1):
                    if b%q in A:
                        assert all(rank[x]<rank[b] for x in range(1,radius+1))
                        assert all(rank[x]<rank[b] for x in range(1,2*b) if (b-x)%q in steps)
                count += 1
    print("Sharp residue examples",count)


if __name__=="__main__":
    residues()
