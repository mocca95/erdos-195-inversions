"""Check the compressed proof directly against order axioms, Python 3."""
import sys,gzip
from itertools import combinations

def check(ok):
    if not ok:
        raise ValueError('invalid proof')

def literal(n,h):
    # Every remaining variable describes a possible comparison i <_p j.
    lit={}
    next_id=1
    for i,j in combinations(range(-n,n+1),2):
        if abs(j)>5*abs(i) or (j==h and abs(i)<h):
            x=1
        elif abs(i)>5*abs(j):
            x=-1
        else:
            next_id+=1
            x=next_id
        lit[i,j],lit[j,i]=x,-x
    return lit

def validate_axioms(n,h,sources):
    V=literal(n,h)
    missing=set(sources)
    missing.discard((1,))
    for a,b,c in combinations(range(-n,n+1),3):
        ab,bc,ca=V[a,b],V[b,c],V[c,a]
        missing.discard((ab,bc,ca))
        missing.discard((-ab,-bc,-ca))
        d=c+b-a
        if d<=n and a+c==2*b:
            cd=V[c,d]
            missing.discard((ab,bc,cd))
            missing.discard((-ab,-bc,-cd))
    check(not missing)

def infer(clause,hints,db):
    # Assume every literal of the proposed clause is false.
    false=set(clause)
    for step,cid in enumerate(hints):
        pending=None
        for lit in db[cid]:
            if lit in false:continue
            if -lit in false or pending not in (None,lit):raise ValueError((clause,hints,cid))
            pending=lit
        if pending is None:
            check(step+1==len(hints))
            return
        false.add(-pending)
    raise ValueError("missing conflict")

def verify(n,h,path):
    db={};sources=[]
    with gzip.open(path,'rt') as f:
        for line in f:
            cid,*body=map(int,line.split())
            check(cid>0 and cid not in db)
            idx=body.index(0)
            clause=tuple(body[:idx])
            if idx+1==len(body):
                sources.append(clause)
            else:
                check(body[-1]==0)
                infer(clause,body[idx+1:-1],db)
            db[cid]=clause
    check(() in db.values())
    validate_axioms(n,h,sources)
    print('OK',n,h,len(sources),'axioms',len(db)-len(sources),'inferences')

if __name__=='__main__':verify(135,20,sys.argv[1])
