"""Finite tests of the request construction. Run with Python 3.10+ without -O."""
from itertools import combinations, permutations, product

if not __debug__:
    raise RuntimeError("Enable assertions.")


def progresses(row, length):
    rank = {x: i for i, x in enumerate(row)}
    for a, b in combinations(row, 2):
        seq = [a + j*(b-a) for j in range(length)]
        if all(x in rank for x in seq) and all(rank[x] < rank[y] for x, y in zip(seq, seq[1:])):
            yield tuple(seq)


def local():
    first = [2, 1, 4, 3]
    assert not list(progresses(first, 3))
    fixed = {(1, 0): 0, (2, 0): 0, (2, 1): 1}
    plus = list(range(5, 10))
    minus = list(range(-9, 0))
    def split(a, b):
        h = (a-b) & (b-a)
        return h, a % h
    variable = sorted({split(a,b) for group in (plus, minus)
                       for a,b in combinations(group,2)} - fixed.keys())
    tests = 0
    for bits in product(range(2), repeat=len(variable)):
        early = fixed | dict(zip(variable, bits))
        def key(x):
            return tuple((x//h % 2) ^ early.get((h,x%h),0) for h in (1,2,4,8))
        pos = first + sorted(plus, key=key)
        neg = [0] + sorted(minus, key=key)
        assert pos.index(6) < pos.index(9)
        assert not list(progresses(pos+neg[::-1], 4))
        for order, sign in ((pos,1), (neg,-1)):
            assert all((b-a)*sign > 0 for a,b,c in progresses(order, 3))
        tests += 1
    print("Choices of local comparison order", tests)
    trials = good = 0
    for i, j in permutations(range(8), 2):
        row = first+[6,9]
        for where, label in sorted([(i,0),(j,-1)]):
            row.insert(where, label)
        trials += 1
        if list(progresses(row, 4)):
            continue
        good += 1
        assert row.index(3) < row.index(0) and row.index(-1) < row.index(0)
    assert (trials, good) == (56,18)
    print("Interleavings, four-free interleavings", trials, good)


def tree():
    # Project onto the vertices and their special comparisons only.
    nodes = [(1, 0)]
    index = 0
    links = []
    pos = []
    through = {}
    while nodes[index][1] < 4:
        x, k = nodes[index]
        index += 1
        for _ in range(k+2):
            q = 2 ** (4+max(pos+[x]).bit_length())
            z = x+q
            nodes.append((z, k+1))
            links.append((x,z))
            pos.extend(j*q-x for j in (2,1,4,3,6,9))
            through[x] = max(pos)
            assert all(3*y < z for y,_ in nodes[:-1])
    rank = {v: j for j,v in enumerate(pos)}
    for x,z in links:
        q = z-x
        assert rank[2*z-3*x] < rank[z-2*x] < rank[3*q-x] < rank[6*q-x] < rank[9*q-x]
        if z in through:
            assert min(w for y,w in links if y==z) > 3*x+through[x]
    print("Vertices, request edges in finite projection", len(nodes), len(links))


def witness():
    # Abstract test of (2) against all schedules with distinct release cuts
    # 1, 2, 3, 4 and a small set of possible thresholds per ordered pair.
    n = 4
    pairs = list(combinations(range(n),2))
    sched = list(product(*(range(i+1, n+1) for i in range(n))))
    for triggers in product((1,2,3,n+1),repeat=len(pairs)):
        def valid(s):
            return all(s[i] < threshold or s[j] <= s[i]
                       for (i,j),threshold in zip(pairs,triggers))
        possible = list(filter(valid,sched))
        minimum = tuple(map(min,zip(*possible)))
        assert valid(minimum)
        # Compare minima from witnesses on all subsets with the full minimum.
        best = [n+1]*n
        for s in product(*(list(range(i+1,n+1))+[0] for i in range(n))):
            if all(s[i] < t or 0 < s[j] <= s[i] for (i,j),t in zip(pairs,triggers)):
                best = [min(x,y) if y else x for x,y in zip(best,s)]
        assert tuple(best)==minimum
    print("Abstract systems of witness obligations", 4**len(pairs))


if __name__ == "__main__":
    local()
    tree()
    witness()
