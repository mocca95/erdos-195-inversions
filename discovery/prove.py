import os,sys,time
from itertools import combinations
from pysat.solvers import Solver
from fractions import Fraction
def run(N,L,mode,solver,limit,out=None):
    n=int(N)
    p,q=Fraction(L).as_integer_ratio()
    labels=list(range(0 if mode=='pos' else -n,n+1))
    start=time.time()
    s=Solver(name=solver,with_proof=bool(out))
    if out:
        lines=open(out+'.cnf','w')
        lines.write(' '*50+'\n')
        nclauses=0
    def add(lits):
        nonlocal nclauses
        s.add_clause(lits)
        if out:
            nclauses+=1
            lines.write(' '.join(map(str,lits))+' 0\n')
    v={}
    vnext=1
    add([1])
    h=int(os.environ.get("PIVOT",0))
    BAND=int(os.environ.get("BAND",n*2))
    EQUAL=int(os.environ.get("EQUAL",0))
    for a,b in combinations(labels,2):
        k=0
        if mode!='same' or a*b>=0:
            if abs(a)*p<q*abs(b)+EQUAL:k=1
            if abs(a)*q+EQUAL>p*abs(b):k=-1
        if b==h and h>0 and abs(a)<h:k=1
        if a==-h and h<0 and abs(b)>-h:k=1
        if b==-h and h<0 and abs(a)>-h:k=-1
        if not k:
            vnext+=1
            k=vnext
        v[a,b]=k
        v[b,a]=-k
    ed=set()
    for a in labels:
        for d in range(1,(n-a)//3+1):
            b,c,e=a+d,a+2*d,a+3*d
            ed.update([(a,b),(b,c),(c,e)])
            add([v[a,b],v[b,c],v[c,e]])
            add([v[b,a],v[c,b],v[e,c]])
    for a,b,c in combinations(labels,3):
        if c-a>BAND:continue
        i,j,k=v[a,b],v[b,c],v[c,a]
        if (a,c) not in ed and abs(k)>1 and c-a>n//3:continue
        if 1 not in (i,j,k):add([i,j,k])
        if -1 not in (i,j,k):add([-i,-j,-k])
    print(sys.argv,h,BAND,s.nof_vars(),s.nof_clauses(),time.time()-start,flush=True)
    if out:
        lines.seek(0)
        lines.write('p cnf %d %d'%(vnext,nclauses))
        lines.close()
    s.conf_budget(int(limit))
    m=s.solve_limited()
    print(sys.argv,h,m,s.accum_stats(),time.time()-start,flush=True)
    if m is None:return
    if not m:
        if out:
            open(out,'w').write('\n'.join(s.get_proof())+'\n')
        return
    p=set(s.get_model())
    print(sorted(labels,key=lambda x:sum(v[y,x] in p for y in labels if y!=x)),flush=True)
if __name__=='__main__':run(*sys.argv[1:])
