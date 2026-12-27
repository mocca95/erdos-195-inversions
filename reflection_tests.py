"""Deterministic finite diagnostics for Reflections and rank distributions."""
from itertools import product
from pathlib import Path
from random import Random
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run without -O to enable all checks")


def shifted(seq,t,m,K,s):
    p={s*x:i for i,x in enumerate(seq,1)}
    assert len(p)==len(seq)
    R=(K+2)*m
    T=max(p[x] for x in range(-R,R+1))
    H=sum(x>0 and y<=T for x,y in p.items())
    P={x for x in p if x>0 and p[x]<=t}
    blocks={}
    for c in sorted(P,key=p.get):
        if c>=K*m:blocks.setdefault(c//(2*m),[]).append(c)
    charges={}
    total=0
    cost=Fraction()
    F=0
    for j,S in blocks.items():
        degrees={}
        for c in S:
            degrees[c]=sum(p[2*b-c]<p[b]<p[c]<p[2*c-b] for b in range(m*j-K*m//2+1,m*j+K*m//2+m))
        Fj=sum(degrees.values());F+=Fj
        ej,c=min([(Fraction(len(S),2),0)]+[(Fraction(i,2)+Fraction(degrees[c],K),c) for i,c in enumerate(S[::-1])])
        assert ej*ej<=Fraction(Fj,K) and ej<=Fraction(Fj,K)
        cost+=ej
        if c==0:continue
        for h in range(1-K*m//2,1+K*m//2):
            bvals=range(m*j+h,m*j+h+m)
            valid=[b for b in bvals if p[b]<=p[c]]
            total+=max(0,S.index(c)+1-2*len(valid))
            for b in valid:
                if p[b]>T:
                    assert abs(2*b-c)<=R and p[2*b-c]<p[b]<p[c]
                    d=2*c-b
                    if d in P:charges[d]=charges.get(d,0)+1
                    else:assert p[d]>p[c]
    assert max(charges.values(),default=0)<=m*(K//3+2)
    assert Fraction(total,2*K*m)>=(Fraction(1,6)-Fraction(2,K))*len(P)-H-Fraction(K*m,2)-cost
    return F

def chain():
    R,L,D,W=14,3,4,20
    def block(nums):return sorted(nums,key=lambda x:tuple((x>>k)&1 for k in range(85)))
    seq=block(range(-R,R+1))
    for i in range(1,2*L+1):
        X=(1<<(12+9*i))
        for k in range(D,-1,-1):
            seq+=block((1 if i<=L else -1)*x for x in range(X<<k,(X+W)<<k))
    pos={x:j for j,x in enumerate(seq)}
    assert len(pos)==len(seq)
    for i,c in enumerate(seq):
        assert all(pos.get(2*b-c,i)>=pos[b] for b in seq[:i])
    return len(seq)

rng=Random(195)
fours=checks=0
for m in (1,2,3,5):
    for K in (6,12,24):
        for _ in range(15):
            R=(K+2)*m
            core=list(range(-R,R+1));rng.shuffle(core)
            mid=list(range(-240,-R))+list(range(R+1,241));rng.shuffle(mid)
            seq=core+mid+list(range(-480,-240))+list(range(241,481))
            for s in (-1,1):
                fours+=shifted(seq,rng.randint(len(core),481),m,K,s);checks+=1
print('oriented windows',checks,'fours counted',fours,'chain length checked',chain())


def check_strip(order):
    assert len(order) == 193
    size=len(order)
    n=(size-1)//8
    M=4*n
    pos={x:i for i,x in enumerate(order)}
    assert sorted(order)==list(range(-M,M+1))
    assert order[0]==0 and max(pos[x] for x in range(-n,n+1))==2*n
    U=[x for x in range(1,n+1) if 3*x>2*n]
    L=[x for x in range(1,n+1) if n<3*x and 2*x<=n]
    for i,j in product(U,L):
        assert pos[i]<min(pos[j],pos[-j]) and pos[-i]<pos[-j]
    for s in (-1,1):
        tree={}
        for i,j in product(U,repeat=2):
            x,y=s*i,s*j
            if pos[x]>=pos[y]:continue
            m=(x-y)&(y-x)
            assert m
            assert tree.setdefault((m,x%m),x&m)==x&m
        for x,y in product([s*i for i in U], [s*j for j in range(1,n+1) if n<3*j<=2*n]):
            if pos[x]<pos[y]:continue
            m=(x-y)&(y-x)
            assert tree.setdefault((m,x%m),y&m)==y&m
        if s==1:
            for m in (1,2):
                assert all(tree.get((m,j),0)==0 for j in range(m))
    count=0
    for a,d in product(range(-M,M+1),range(1,2*M//3+1)):
        if a+3*d>M:continue
        count+=1
        t=[pos[a+i*d] for i in range(4)]
        assert t!=sorted(t) and t!=sorted(t,reverse=True)
    print(f'n={n}, M={M}, checked {count} unoriented fours')

check_strip(list(map(int, Path(__file__).with_name("strip24.txt").read_text().split())))


def check_ranks():
    # Finite grids illustrate the exact circular model. The continuous
    # uniqueness assertion in Section 2 is proved separately in the text.
    pairs = 0
    for q in range(4, 65):
        xy, yz = set(), set()
        for x, z in product(range(q), repeat=2):
            y = (x + z) % q
            assert not x < y < z
            assert (x > y) == (z > y)
            assert y - x + q * (x > y) == z
            xy.add((x, y))
            yz.add((y, z))
        assert len(xy) == len(yz) == q*q
        pairs += q*q
    e = Fraction(1, 10**20)
    assert 150 + 2 * (52 + 210 + 52 + 1) < 1000
    assert Fraction(1, 2000**2 * 5) - 6 * 10**7 * e * 9 > e**2
    assert 30 - 12 - 4 > 0 and 12 + 3 * (32 - 10 + 4) < 100
    print("rank grids", 61, "pairs", pairs, "rational margins OK")


def check_two_blocks():
    total = 0
    for m in (4, 8, 16):
        n = 21*m
        M = 3*n + 5*m
        width = (2*M).bit_length()
        def key(x):
            return tuple((x >> k) & 1 for k in range(width))
        labels = sorted(range(-M, M+1), key=key)
        order = [x for x in labels if abs(x) <= 11*m]
        order += [x for x in reversed(labels) if abs(x) > 11*m]
        p = {x:i for i,x in enumerate(order)}
        for d in range(1, 2*M//3 + 1):
            for a in range(-M, M-3*d+1):
                x, y, z, w = (p[a+i*d] for i in range(4))
                assert not (x < y < z < w or x > y > z > w)
                total += 1
        for c in range(2*n-m, 2*n+m+1):
            for q in (2, 4, 8, 16):
                # Full residue classes seen in the reverse binary segment.
                full = sum(key(r)[:q.bit_length()-1] > key(c)[:q.bit_length()-1]
                           for r in range(q))
                for center, radius in ((n, 5*m), (2*n, m), (3*n, 5*m)):
                    size = 2*radius+1
                    seen = sum(p[x] < p[c] for x in range(center-radius, center+radius+1))
                    assert abs(q*seen - size*full) <= size + q*(q+1)
    print("two-block orders", 3, "unoriented progressions checked", total)


check_ranks()
check_two_blocks()


def check_positive_bound():
    # m=1, K=24. The prefix contains 1050 positive labels, including
    # the 26 in B_26. No avoidance outside the tested family is assumed.
    seq = sorted(range(-26, 27), key=lambda x: tuple((x >> k) & 1 for k in range(6)))
    seq += list(range(2048, 3072))
    t = len(seq)
    pref = set(seq)
    seq += [x for x in range(-5000, 5001) if x not in pref]
    for s in (-1, 1):
        assert shifted([s*x for x in seq], t, 1, 24, s) == 0
    M = sum(x > 0 for x in pref)
    lower = (Fraction(1, 6) - Fraction(2, 24))*M - 53 - 12
    assert lower == Fraction(45, 2)
    print("nonzero lower bound", lower, "both signs, no counted fours")


check_positive_bound()
