"""Finite two-anchor obstruction. Run without arguments for independent checks."""
from itertools import combinations
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
def clauses(N):
    Q=range(2,N+1)
    w={}
    for i,(a,b) in enumerate(combinations(Q,2),1):
        w[a,b]=i
        w[b,a]=-i
        if b in (2*a,2*a+1):
            yield (-i,)
    for a,b,c in combinations(Q,3):
        q=w[a,b],w[b,c],w[c,a]
        yield q
        yield tuple(-v for v in q)
    for a,b in combinations(Q,2):
        c,d=2*b-a,3*b-2*a
        if d<=N:
            q=w[a,b],w[b,c],w[c,d]
            yield q
            yield tuple(-v for v in q)
def discover():
    from pysat.solvers import Solver
    with Solver(name='cd195',bootstrap_with=clauses(50),with_proof=True) as s:
        if s.solve():
            raise ValueError('unexpected solution')
        rows=[l for l in s.get_proof() if not l.startswith('d ')]
        (ROOT/'two_discovered.rup').write_text('\n'.join(rows)+'\n')
    with Solver(name='cd195',bootstrap_with=clauses(49)) as s:
        if not s.solve():
            raise ValueError('missing solution')
        v=set(s.get_model())
        wins={i:0 for i in range(2,50)}
        for i,(a,b) in enumerate(combinations(wins,2),1):
            wins[b if i in v else a]+=1
        L=sorted(wins,key=wins.get)
        (ROOT/'two49_discovered.txt').write_text(' '.join(map(str,L))+'\n')
def check():
    w=list(map(int,(ROOT/'two49.txt').read_text().split()))
    if sorted(w)!=list(range(2,50)):
        raise ValueError('not a permutation')
    p={a:i for i,a in enumerate(w)}
    for a,b in combinations(w,2):
        if b in (2*a,2*a+1):
            raise ValueError('wrong order of a doubling')
        c,d=2*b-a,3*b-2*a
        if d in p and p[b]<p[c]<p[d]:
            raise ValueError('ordered progression')
    print('Checked a four-free witness on [2,49] with all doubling edges')
    db=list(clauses(50))
    incidence={}
    def index(row):
        for v in row:
            incidence.setdefault(v,[]).append(row)
    for row in db:index(row)
    units=[r[0] for r in db if len(r)==1]
    def rup(row):
        stack=units+[-v for v in row]
        assigned=set()
        while stack:
            v=stack.pop()
            if v in assigned:continue
            if -v in assigned:return True
            assigned.add(v)
            for c in incidence.get(-v,()):
                missing=[u for u in c if -u not in assigned]
                if not missing:return True
                if len(missing)==1:stack.extend(missing)
        return False
    count=0
    for line in (ROOT/'two.rup').read_text().splitlines():
        count+=1
        *r,last=map(int,line.split())
        if last or 0 in r or not rup(r):
            raise ValueError('invalid clause',count,r)
        if not r:
            print('Checked',len(db),'axioms and',count,'RUP lines. Contradiction on [2,50].')
            return
        if len(r)==1:units.append(r[0])
        index(r)
    raise ValueError('empty clause not found')
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='discover':discover()
    check()
