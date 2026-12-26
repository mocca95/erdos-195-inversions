"""Generate a candidate DRAT certificate. Independent replays do not use this script."""
from itertools import combinations
from pysat.solvers import Solver

M = 108
labels = list(range(-M, M+1))
solver = Solver(name='cd195', with_proof=True)
v = {}
def early(x, y):
    return abs(x) <= 27 < abs(y) or abs(x) <= 3 and abs(y) >= 7

# Keep unused variable numbers during search. The compact proof removes them.
for i, (a, b) in enumerate(combinations(labels, 2), 2):
    lit = 1 if early(a, b) else -1 if early(b, a) else i
    v[a, b], v[b, a] = lit, -lit

with open('nested.cnf', 'w') as cnf:
    cnf.write(' '*50+'\n')
    count = 0

    def add(lits):
        global count
        count += 1
        cnf.write(' '.join(map(str, lits))+' 0\n')
        solver.add_clause(lits)

    add([1])
    edges = set()
    for a in labels:
        for h in range(1, (M-a)//3+1):
            b, c, d = a+h, a+2*h, a+3*h
            for clause in ([v[b,a], v[c,b], v[d,c]], [v[a,b], v[b,c], v[c,d]]):
                if 1 in clause:
                    continue
                edges.update(map(abs, clause))
                add(clause)

    # A subset of the transitivity clauses suffices. These three passes
    # preserve the order of the original discovery run, including repeats.
    for group in (range(-27,28), list(range(-M,-27))+list(range(28,M+1)), range(-3,4)):
        for a,b in combinations(group,2):
            if v[a,b] <= 1 or v[a,b] not in edges:
                continue
            for c in range(b+1, min(M, b+2*M//3)+1):
                if min(v[a,c],v[b,c])<=1 or v[a,c] not in edges or v[b,c] not in edges:
                    continue
                t = (v[a,b], v[b,c], v[c,a])
                add(t)
                add([-x for x in t])
    cnf.seek(0)
    cnf.write('p cnf %s %s' % (1+len(v)//2, count))

solver.conf_budget(50000)
if solver.solve_limited() is not False:
    raise RuntimeError('No refutation found')
with open('nested.drat', 'w') as out:
    out.write('\n'.join(solver.get_proof())+'\n')
