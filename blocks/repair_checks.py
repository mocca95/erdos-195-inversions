"""Finite tests of the arithmetic and branch claims of repair.md."""
if not __debug__:
    raise RuntimeError("Enable assertions.")
from random import Random

def test(step,r,K,seed):
    # All labels are in one class r modulo step = q*u with u odd.
    rng=Random(seed)
    preferences=[rng.randrange(2) for _ in range(1<<15)]
    def path_rep(path):
        # Zero in path means preferred negative child.
        m=0
        for k,bit in enumerate(path):
            m|=(bit^preferences[(1<<k)+m])<<k
        return r+step*m
    def path_of(x,depth):
        m,rem=divmod(x-r,step)
        assert rem==0
        return tuple(((m>>k)&1)^preferences[(1<<k)+(m%(1<<k))]
                     for k in range(depth))
    def inside(path,left,right):
        x0=path_rep(path)
        res=left+(x0-left)%(step<<len(path))
        assert left<=res<=right
        assert path_of(res,len(path))==path
        return res
    def digits(i,k):
        return tuple((i>>j)&1 for j in reversed(range(k)))
    def target(h,idx):
        return h+(0,)+digits(idx,4)
    def marker(h,j):
        return inside(target(h,16-4*j),-13*K,-12*K)
    def signs(x,z):
        p,q=path_of(x,15),path_of(z,15)
        i=next(i for i in range(15) if p[i]!=q[i])
        return p[i],q[i]
    def upper(x,z):
        assert signs(x,z)==(0,1)
        if x>=-5*K:
            c,d=2*x-z,3*x-2*z
            assert K<c<d<=29*K
            assert signs(c,d)==(1,0)
    thresholds=[-5*K-1,-((21*K+9)//10),-((13*K+19)//20),K//10]
    hits=[0]*3
    for j in (1,2,3):
        for depth in range(3+4*(3-j)):
            for idx in range(1<<depth):
                h=digits(idx,depth)
                mark=marker(h,j)
                for start in [-5*K,-4*K,-3*K,-2*K,-K,0,thresholds[j]-(step<<(depth+1))]:
                    if start+(step<<(depth+1))>thresholds[j]:
                        continue
                    b=inside(h+(1,),start,thresholds[j])
                    pp=target(h,19-4*j)
                    a0=2*b-path_rep(pp)
                    left=(9*K+9)//10
                    a=left+(a0-left)%(step<<len(pp))
                    assert left<=a<=K
                    assert signs(a,b)==(0,1)
                    assert 17*K<=10*(2*a-b) and 3*a-2*b<=13*K
                    assert signs(2*a-b,3*a-2*b)==(1,0)
                    c,d=2*b-a,3*b-2*a
                    assert -17*K<=d<c<=thresholds[j-1]
                    assert path_of(c,len(pp))==pp
                    assert signs(c,d)==(0,1)
                    if c<-5*K:
                        assert signs(mark,c)==(0,1)
                        hits[0]+=1
                    else:
                        assert j>1 and pp[-1]==1
                        m=marker(pp[:-1],j-1)
                        assert signs(mark,m)==(0,1)
                        assert signs(m,c)==(0,1)
                        hits[1]+=1
                    if j>1:
                        old=marker(h,j-1)
                        upper(c,old)
                        assert signs(old,d)==(0,1)
                        hits[2]+=1
    return hits

cases=0
total=[0]*3
for q in (1,8,256):
    for u in (1,5,17,257):
        m=q*u
        h=test(m,(13*u+23*q)%m,(1<<20)*m+u+q,q+u)
        total=[a+b for a,b in zip(total,h)]
        cases+=1
print("Trees, external third terms, inner third terms, upper markers:",cases,*total)
for z in ((1<<20), (1<<20)+1, (1<<21)):
    for u in range(9,2048,2):
        # The counting inequality fails when v is at most u/20.
        assert 20*(2*u*z-1)>19*u*(33*z/20+2)+u*(6*z+1)
print("Odd moduli tested for the disjointness bound:",3*len(range(9,2048,2)))
