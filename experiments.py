"""Restrict each infinite order to [-192,192]. No test here proves an infinite claim."""
if not __debug__: raise RuntimeError("Run these tests with assertions enabled.")
from itertools import combinations_with_replacement
N=192
B=range(-N,N+1)
J=(N*2).bit_length()
def run(ks):
    positions={}; visits={}; upper=1
    for t in range(1,len(ks)):
        if len(positions) == len(B):break
        pref=[]
        for s in range(J):
            v=t
            while ks[v]<=s:v+=2
            pref.append(int(t%2==0)^(((v-t)//2)%2))
        def rankbits(x):return tuple((x >> s & 1)^pref[s] for s in range(J))
        k=ks[t]
        m=2**k
        for x in sorted(B,key=rankbits):
            if (t%2==1)!=(x>=0) or x in positions: continue
            j=sum((b<<(k-1-s)) for s,b in enumerate(rankbits(x)[:k]))
            if abs(x)<=8*upper*3**(m-1-j):
                positions[x]=len(positions);visits[x]=t
        upper=upper*8*3**(m-1)
    assert len(positions)==len(B)
    counts=[0,0,0]
    for a in B:
        for d in range((-N-a)//3,(N-a)//3+1):
            if not d:continue
            b,c,e,f=a+d,a+2*d,a+3*d,a+4*d
            if e not in B or not positions[a]<positions[b]<positions[c]<positions[e]:continue
            assert f not in B or positions[f]<positions[e], (ks,a,d)
            s=(d&-d).bit_length()-1
            if (b>=0)==(c>=0)==(e>=0):
                assert s>=ks[visits[b]],(ks,a,d)
                counts[0]+=1
            elif (b>=0)!=(c>=0):
                assert s>=ks[visits[a]],(ks,a,d)
                counts[1]+=1
            else:
                raise ValueError((ks,a,d))
            if 0 in (a,b,c,e):counts[2]+=1
    return counts
out=[]
for k in combinations_with_replacement(range(6),4):
    ks=(0,0,0)+k+tuple(range(6,16))
    out.append(run(ks))
print(len(out),'schedules. Fours of cases 1, 2 and containing 0:',tuple(map(sum,zip(*out))))

# Exact constants and intentionally invalid certificates.
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
from verify import verify

q = Fraction(131,26)
assert q == min(Fraction(j,i) for i in range(1,136) for j in range(5*i+1,136))
assert q * Fraction(19,20)**32 < 1 <= q * Fraction(19,20)**31
margin = Fraction(1,26) - 2*(1+q)/1000
assert margin > Fraction(1,50)
print("Minimum ratio", q, "descent steps", 32, "affine margin", margin)
with TemporaryDirectory() as tmp:
    path = Path(tmp) / "control.gz"
    for data in ("1 1 0\n", "1 1 0\n1 0 1 0\n", "1 1 0\n2 0 1 0\n",
                 "1 0\n", "1 1 0\n2 -1 0\n3 0 1 2 0\n"):
        with gzip.open(path, "wt") as f:
            f.write(data)
        try:
            verify(4, 2, path)
        except ValueError:
            continue
        raise ValueError("false certificate accepted")
print("Invalid certificates rejected", 5)
