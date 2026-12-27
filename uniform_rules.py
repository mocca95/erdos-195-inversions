"""Verify the finite transition rule with integer arithmetic."""
from collections import defaultdict
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run without -O or PYTHONOPTIMIZE")

weights = {(0,0,0):7, (0,2,0):5, (1,1,1):12, (2,1,2):10,
           (2,2,4):2, (3,0,1):3, (3,1,3):9, (4,1,3):1,
           (4,1,4):6, (4,2,7):5, (5,0,2):7, (5,2,8):5,
           (6,1,5):12, (7,1,6):10, (7,2,12):2, (8,0,3):7,
           (8,2,15):5}

@lru_cache(None)
def paths(x, inverse, children):
    if not inverse and not children:
        return {x:''}
    out = {}
    if inverse and x % 3 != 1:
        z = (2*x+1)//3
        assert (3*z+1)//2 == x
        for y,path in paths(z, inverse-1, children).items():
            out[y] = 'T'+path
    if children:
        for i in [0,1]:
            for y,path in paths(2*x+i,inverse,children-1).items():
                out[y] = str(i)+path
    return out

def apply(x,path):
    for c in path:
        if c=='T':
            assert x % 3 != 1
            x = (2*x+1)//3
        else:
            x = 2*x+int(c)
    return x

rows,cols,counts = [0]*9,[0]*16,defaultdict(int)
for (r,l,y),w in sorted(weights.items()):
    m = 2**(2+l)
    assert 0<=y<m and w>0
    p=paths(r,2,l)[y]
    assert p.count('T')==2 and len(p)==2+l
    # Track aq+b as an affine function, with q arbitrary.
    a,b=9,r
    for symbol in p:
        if symbol=='T':
            assert a%3==0 and b%3!=1
            a,b=2*(a//3),(2*b+1)//3
        else:
            a,b=2*a,2*b+int(symbol)
    assert (a,b)==(m,y)
    for q in range(1000):
        assert apply(9*q+r,p)==m*q+y
    print(r,l,y,w,p)
    rows[r]+=w
    counts[l]+=w
    for z in range(y,16,m):
        cols[z]+=m*w
assert rows==[12]*9 and cols==[108]*16 and sum(l*t for l,t in counts.items())==108
print(rows,cols,sorted(counts.items()))
print('Mean log ratio = log(8/9) < 0')
