"""Finite tests of the short-interval witness construction. Python 3.10+."""
if not __debug__:
    raise RuntimeError("Enable assertions.")
from collections import Counter
from random import Random

def one(K,s,prefer,V):
    def in_p(x):
        return 0<=x<=s or K<=2*x<=K+18*s or K-3*s<=x<=K
    def in_n(x):
        return 2*s<=-x<=9*s or K<=-2*x<=K+16*s or K+5*s<=-x<=K+16*s
    def in_i(x):
        return K<x<=K+18*s
    def in_j(x):
        return 3*K<=2*x<=3*K+52*s or 2*K<=x<=2*K+10*s or 5*K<=2*x<=5*K+52*s
    def test(a,b):
        c,d=2*b-a,3*b-2*a
        assert in_i(c) and in_j(d)
        if (d-c)%2:
            assert d%2!=prefer
        else:
            assert (d-c)%4==2 and d%4==V
        return a,b,c,d
    counts = [Counter() for _ in range(6)]
    for u in range(2*s,3*s+1):
        if -u%4!=V:
            continue
        for h in range(s,2*s+1):
            if h%4:
                continue
            initial = tuple(-(u+j*h) for j in range(4))
            assert all(in_n(z) for z in initial)
            for i in range(3):
                y,Y = u+i*h,u+(i+1)*h
                for r in range(s,3*s//2+1):
                    x = K+2*y+r
                    if -x%2!=prefer:
                        continue
                    w = 2*x-Y
                    for b in range(s//2+1):
                        if (x-b-2*(-V))%8:
                            continue
                        t=(x-b)//2
                        R=2*b+t
                        assert -t%4==V and in_p(x-2*Y) and in_p(R) and in_p(b)
                        assert in_n(-x) and in_n(-t)
                        assert 0<w<=2*K+23*s
                        if i==0:
                            counts[0][initial]+=1
                        for z,quad in enumerate(((x-2*Y,-Y,-x,-w),
                                                 (R,b,-t,-x),
                                                 test(-x,-y),test(b,R),test(-w,-t)),1):
                            a1,b1,c1,d1=quad
                            assert b1-a1==c1-b1==d1-c1
                            counts[z][quad]+=1
    assert sum(counts[0].values())*16384>=s**4
    combined = sum(counts,Counter())
    peak=max(combined.values())
    assert peak<=60*s*s
    return sum(combined.values()),peak
n=tests=peak=0
for s in (32,33,37,48):
    for K in range(100*s,100*s+8):
        for V in range(4):
            q,p = one(K,s,1-V%2,V)
            tests+=q
            peak=max(peak,p)
            n+=1
print("Cases, parameter records checked across all branches, peak multiplicity:",n,tests,peak)
