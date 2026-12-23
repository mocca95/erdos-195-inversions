"""Preserve original DIMACS and LRAT clause IDs; omit all LRAT deletions.
This extractor is untrusted. Verification uses only the resulting file.
"""
import gzip,sys
prefix=sys.argv[1]
with open(prefix+'.drat.cnf') as f:
    _,_,nv,nc=f.readline().split()
    nc=int(nc)
sources=set()
with open(prefix+'.lrat') as f:
    k=0
    for line in f:
        if ' d ' in line:continue
        L=list(map(int,line.split()))
        i=L.index(0)
        refs=L[i+1:-1]
        assert min(refs)>0
        sources.update(a for a in refs if a<=nc)
        k+=1
print(k,'learned',len(sources),'sources')
with gzip.GzipFile(prefix+'.rup.gz','wb',compresslevel=5,mtime=0) as out:
    with open(prefix+'.drat.cnf') as f:
        next(f)
        for cid,line in enumerate(f,1):
            if cid in sources:
                out.write((str(cid)+' '+line).encode('ascii'))
    with open(prefix+'.lrat') as f:
        for line in f:
            if ' d ' in line: continue
            out.write(line.encode('ascii'))
