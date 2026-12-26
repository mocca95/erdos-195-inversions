"""Forward unit-propagation replay of the two-cut certificate. Python 3."""
import gzip
import sys
from itertools import combinations

M = 108

def require(test):
    if not test:
        raise ValueError('bad nested-cut proof')

def forced(i, j):
    return abs(i) <= 27 < abs(j) or abs(i) <= 3 and abs(j) >= 7

def variables():
    V = {}
    top = 1
    for i, j in combinations(range(-M, M+1), 2):
        if forced(i, j):
            lit = 1
        elif forced(j, i):
            lit = -1
        else:
            top += 1
            lit = top
        V[i, j], V[j, i] = lit, -lit
    return V, top

def sources_ok(V, sources):
    missing = set(sources)
    missing.discard((1,))
    for a, b, c in combinations(range(-M, M+1), 3):
        x, y, z = V[a,b], V[b,c], V[c,a]
        missing.discard((x,y,z))
        missing.discard((-x,-y,-z))
        d = c + b - a
        if d <= M and a + c == 2*b:
            z = V[c,d]
            missing.discard((x,y,z))
            missing.discard((-x,-y,-z))
    require(not missing)

def infer(clause, hints, db):
    # Assume the whole new clause false, then propagate in hint order.
    false = set(clause)
    for step, cid in enumerate(hints):
        require(0 < cid < len(db))
        pending = None
        for lit in db[cid]:
            if lit in false:
                continue
            require(-lit not in false and pending in (None, lit))
            pending = lit
        if pending is None:
            require(step + 1 == len(hints))
            return
        false.add(-pending)
    raise ValueError('missing final conflict')

def verify(path):
    V, top = variables()
    db = [None]
    sources = []
    derived = False
    with gzip.open(path, 'rt') as f:
        for line in f:
            cid, *body = map(int, line.split())
            require(cid == len(db) and db[-1] != ())
            i = body.index(0)
            clause = tuple(body[:i])
            require(all(0 < abs(x) <= top for x in clause))
            if i+1 == len(body):
                require(not derived and bool(clause))
                sources.append(clause)
            else:
                derived = True
                require(body[-1] == 0)
                infer(clause, body[i+1:-1], db)
            db.append(clause)
    require(db[-1] == ())
    sources_ok(V, sources)
    print('OK', len(sources), 'axioms', len(db)-1-len(sources), 'inferences')

if __name__ == '__main__':
    verify(sys.argv[1])
