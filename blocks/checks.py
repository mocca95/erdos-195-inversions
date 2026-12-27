"""Finite tests of blocks/README.md, independent of the mathematical proof. Python 3.10+."""
if not __debug__:
    raise RuntimeError("Enable assertions.")
from fractions import Fraction
from random import Random

def budget_tests():
    partitions = leaves = varied = max_len = 0
    # T_j=32^j, e(T_j)=1/(j+1). Only sample values at the T_j are used.
    # At full-root scale a partition has very many leaves, so test small subtrees.
    for depth in range(7, 13):
        for start in range(3, 54):
            j = start
            total = Fraction()
            n = 0
            firstdepth = lastdepth = depth
            while total < Fraction(1, 2**depth):
                k = max(depth, (128 * (j+1)-1).bit_length())
                w = Fraction(1, 2**k)
                if n == 0:
                    firstdepth = k
                assert k >= lastdepth
                lastdepth = k
                assert total % w == 0 and w <= Fraction(1,128*(j+1))
                if k > depth:
                    assert 2*w > Fraction(1,128*(j+1))
                total += w
                t = 32**j
                assert 15*t*w+1 <= Fraction(t,4*(j+1))
                assert Fraction(32*t,j+2) >= Fraction(2*t,j+1)
                j += 1
                n += 1
            assert total == Fraction(1, 2**depth)
            partitions += 1
            leaves += n
            max_len = max(max_len, n)
            varied += lastdepth > firstdepth
    print("Budget tests. Subtrees, leaves, varying depth, maximum leaves:",
          partitions, leaves, varied, max_len)

def listing_tests():
    # Simulate the restrictions of three stages to [-N,N]. The first stage
    # uses deliberately small cutoffs and various binary leaf trees. In
    # both later stages we may choose L so large that all test labels lie
    # in distinct nodes at depth L, and the least cutoff exceeds N.
    # The numerical e-bound is tested separately, not required for order tests.
    N = 144
    labels = range(-N,N+1)
    levels = (2*N).bit_length()
    rng = Random(197195)
    count = tested = hits = tagged = 0
    bysign = {}
    for first_positive in (False,True):
        for lengths in [(0,), (1,1), (1,2,2), (2,2,1), (2,2,2,2)]:
            for initial in (3,6,9,12,24,42,63,90):
                for _ in range(2):
                    # E is the child preferred in ordinary positive visits.
                    # At a fresh leaf both first signs use B = 1-E.
                    E = {(k,r):rng.randrange(2)
                         for k in range(levels) for r in range(1<<k)}
                    def bits(x):
                        return tuple(((x>>k)&1)^E[k,x%(1<<k)] for k in range(levels))
                    paths = {x:bits(x) for x in labels}
                    where = {}
                    start = 0
                    for j,m in enumerate(lengths):
                        width = 1<<(levels-m)
                        assert start%width == 0
                        for z in range(start,start+width):
                            where[z] = (j,m,initial*32**j)
                        start += width
                    assert start == 2**levels
                    loc = {}
                    leaf = {}
                    for x,path in paths.items():
                        # Larger cutoffs are traversed earlier in the first batch.
                        z = sum((bit^first_positive)<<(levels-1-k)
                                for k,bit in enumerate(path))
                        j,m,K = leaf[x] = where[z]
                        reverse = tuple(1-b for b in path)
                        positive = x >= 0
                        if first_positive == positive and abs(x) <= K:
                            loc[x] = (0,-j,reverse[m:])
                        elif first_positive == positive:
                            loc[x] = (2, path if positive else reverse)
                        elif first_positive:
                            # Negative root order is reversed versus positive.
                            # Traverse first-stage leaves from lesser to greater K.
                            loc[x] = (1,j,abs(x)>K,
                                      reverse[m:] if abs(x)>K else path[m:])
                        else:
                            loc[x] = (1,path)
                    assert len(set(loc.values())) == len(labels)
                    p = {x:i for i,x in enumerate(sorted(labels,key=loc.get))}
                    count += 1
                    for a in labels:
                        for step in range(-((N+a)//3),(N-a)//3+1):
                            if not step:
                                continue
                            b,c,d,f = (a+step,a+2*step,a+3*step,a+4*step)
                            tested += 1
                            h = (abs(step) & -abs(step)).bit_length()-1
                            designated = paths[a][h] == 1
                            j,m,K = leaf[a]
                            exception = (h >= m and max(abs(a),abs(b)) <= K
                                         and -5*K <= d < -K)
                            predicted = (exception and designated and
                                         (a >= 0 if first_positive else a < 0 and c < -K))
                            assert predicted == (p[a]<p[b]<p[c]<p[d])
                            if not p[a]<p[b]<p[c]<p[d]:
                                continue
                            hits += 1
                            assert f not in p or p[f]<p[d]
                            j,m,K = leaf[a]
                            assert leaf[b]==leaf[c]==leaf[d]==leaf[a]
                            assert step<0 and step%(1<<m)==0
                            assert max(abs(a),abs(b))<=K
                            assert -5*K<=d<c and d<-K and 3*c<-K
                            shape = ''.join('+' if x>=0 else '-' for x in (a,b,c,d))
                            bysign[shape] = bysign.get(shape,0)+1
                            if c >= -K:
                                tagged += 1
    print("Restrictions, oriented progressions, fours, fours with c in inner group:",
          count,tested,hits,tagged)
    print("Sign patterns of fours:", sorted(bysign.items()))

def obstruction_tests():
    pairs = 0
    for m in range(6):
        for r in range(2**m):
            for bit in (0,1):
                q = 2**(m+1)
                K = 120*q
                for a in range(r+bit*(q//2),K,q):
                    if not 85*K<100*a<90*K:
                        continue
                    for b in range(r+(1-bit)*(q//2),K,q):
                        if not 5*K<100*b<10*K:
                            continue
                        c,d = 2*b-a,3*b-2*a
                        assert -K<c<0 and -5*K<=d<-K
                        assert (c-a)%q==(d-b)%q==0
                        pairs += 1
    print("Pairs forcing a four with either preference:",pairs)

def transversal_tests():
    pair_count = trials = 0
    for m in range(6):
        q = 1 << m
        for r in range(q):
            for bit in (0, 1):
                for u in (1, 3, 5, 9):
                    K = 349*q*u+7
                    # A is the class r mod q with an extra constraint mod u.
                    for residue in range(u):
                        start = next(x for x in range(r+bit*q, 2*q*u, 2*q)
                                     if x%u == residue)
                        other = (start+q*u)%(2*q*u)
                        def members(z, lo, hi):
                            step = 2*q*u
                            first = z+step*((lo*K//100-z)//step+1)
                            return range(first, (hi*K+99)//100, step)
                        for pos in (False, True):
                            aa = members(start, 85, 90) if pos else members(start, -10, -5)
                            bb = members(other, 5, 10) if pos else members(other, -90, -85)
                            n = min(len(aa),len(bb))
                            assert 40*q*u*(n+1) >= K
                            used = set()
                            for a,b in zip(aa,bb):
                                c,d = 2*b-a, 3*b-2*a
                                if pos:
                                    assert 0 < b < a <= K and -K < c < 0
                                else:
                                    assert -K < b < a < 0 and c < -K
                                assert -5*K < d < -K
                                for x in (a,b,c,d):
                                    assert x%q == r and x%u == residue and x
                                    assert x not in used
                                    used.add(x)
                                pair_count += 1
                            trials += 1
    print("Matching trials and disjoint fours within trials:",trials,pair_count)


if __name__ == '__main__':
    budget_tests()
    listing_tests()
    obstruction_tests()
    transversal_tests()
