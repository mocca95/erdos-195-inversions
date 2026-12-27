"""Finite check of the four windows. Python 3."""
if not __debug__:
    raise RuntimeError("Enable assertions.")
from itertools import permutations, product

def rotate(p,k):
    return p[k:]+p[:k]

def noncircular():
    p=(1,2,3,4)
    monotone={rotate(q,k) for k in range(4) for q in (p,p[::-1])}
    return set(permutations(p))-monotone

def patterns(preferred,even,odd):
    ranks=[2*int((r%2)!=preferred)+(r//2 ^ (even,odd)[r%2]) for r in range(4)]
    for start in range(4):
        for letters in product((0,1), repeat=4):
            q=[x if not h else 7-x for x,h in zip(rotate(ranks,start), letters)]
            yield tuple(sorted(q).index(x)+1 for x in q),letters.count(0)

if __name__=="__main__":
    target=set(product(noncircular(),(1,2,3)))
    for tree in product((0,1), repeat=3):
        pairs=set(patterns(*tree))
        crossing={(p,t) for p,t in pairs if 1<=t<=3}
        assert crossing==target
        assert {p for p,t in pairs}==noncircular()
        print(tree,len(crossing))

def ternary(n):
    if n<=1:
        return list(range(n))
    return [3*x+r for r in range(3) for x in ternary((n+2-r)//3)]

def extremes(order):
    pos={x:i for i,x in enumerate(order)}
    n=len(pos)
    total=bad=0
    for d in range(1,(n+2)//3):
        for a in range(n-3*d):
            b,c,e=(pos[a+i*d] for i in range(1,4))
            low,high=sorted((pos[a],e))
            total+=1
            if low<min(b,c) and max(b,c)<high:
                bad+=1
    return total,bad

if __name__=='__main__':
    for n in (27,81,243,729):
        order=ternary(n)
        assert sorted(order)==list(range(n))
        total,bad=extremes(order)
        print(n,total,bad)
        assert not bad
