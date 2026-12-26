"""Extract a candidate proof. The two replays validate it independently."""
import gzip
from itertools import combinations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from nested_verify import variables

V, _ = variables()
rename = {1:1}
for k, (i,j) in enumerate(combinations(range(-108,109),2),2):
    rename[k] = V[i,j]

def lit(x):
    return rename[abs(x)] * (1 if x>0 else -1)

with open('nested.cnf') as f:
    n = int(next(f).split()[-1])
steps = []
used = set()
with open('nested.lrat') as f:
    for row in f:
        if ' d ' in row:
            continue
        row = list(map(int,row.split()))
        i = row.index(0)
        refs = row[i+1:-1]
        if min(refs) <= 0:
            raise ValueError('only RUP hints are supported')
        used.update(a for a in refs if a<=n)
        steps.append((row[0], tuple(map(lit,row[1:i])), refs))
outids = {}
axids = {}
last = 0
with open('nested.rup.gz','wb') as raw, gzip.GzipFile(
        filename='backup.rup', fileobj=raw, mode='wb', compresslevel=7, mtime=0) as out:
    # The gzip name preserves the original discovery header for bytewise reproduction.
    with open('nested.cnf') as f:
        next(f)
        for k,row in enumerate(f,1):
            if k not in used:
                continue
            clause = tuple(map(lit,map(int,row.split()[:-1])))
            if clause not in axids:
                last += 1
                axids[clause] = last
                out.write((' '.join(map(str,[last,*clause,0]))+'\n').encode())
            outids[k] = axids[clause]
    for k,clause,refs in steps:
        last += 1
        out.write((' '.join(map(str,[last,*clause,0,*(outids[r] for r in refs),0]))+'\n').encode())
        outids[k] = last
print(len(used), len(axids), len(steps))
