"""Independent certificate checker for short.md. Python 3.10+."""
from itertools import combinations, permutations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions.")

root = Path(__file__).parent
universe = range(-180, 181)
pairs = sorted(combinations(universe, 2), key=lambda p: p[::-1])
variables = dict(enumerate(pairs, 1))


def lit(v):
    x, y = variables[abs(v)]
    return (x, y) if v > 0 else (y, x)


def block(x):
    return 0 if 0 <= x <= 30 else 1 if x < 0 else 2


def prescribed(x, y):
    if min(x, y) < -10:
        return False
    if block(x) != block(y):
        return block(x) < block(y)
    bit = (y - x) & (x - y)
    return (x // bit) % 2 == int(block(x) == 0)


def axiom(row):
    """Check all allowed orders on the support of a claimed clause."""
    edges = [lit(v) for v in row]
    verts = set(x for arc in edges for x in arc)
    assert 2 <= len(verts) <= 4 and min(verts) >= -152
    for order in permutations(verts):
        if any(prescribed(y, x) for x, y in combinations(order, 2)):
            continue
        if len(order) == 4:
            a, b, c, d = order
            if b - a == c - b == d - c:
                continue
        assert any(order.index(x) < order.index(y) for x, y in edges), row


def read(name):
    for line in (root / name).read_text().splitlines():
        if line.startswith("p "):
            assert name == "short.core" and line == "p cnf 64980 3266"
            continue
        *row, z = map(int, line.split())
        assert z == 0 and all(0 < abs(v) <= len(pairs) for v in row)
        yield row


inc = {}
units = []


def add(row):
    for v in row:
        inc.setdefault(v, []).append(row)
    if len(row) == 1:
        units.append(row[0])


def rup(row):
    """A contradiction from the negation of the new clause."""
    todo = units + [-v for v in row]
    yes = set()
    while todo:
        v = todo.pop()
        if v in yes:
            continue
        if -v in yes:
            return True
        yes.add(v)
        for clause in inc.get(-v, ()):
            free = [u for u in clause if -u not in yes]
            if not free:
                return True
            if len(free) == 1:
                todo.extend(free)
    return False


axioms = list(read("short.core"))
assert len(axioms) == 3266
for row in axioms:
    axiom(row)
    add(row)
print(len(axioms), "axioms checked by enumeration")
proof = list(read("short.trim"))
assert len(proof) == 71 and proof[-1] == []
for n, row in enumerate(proof, 1):
    assert rup(row), (n, row)
    add(row)
print(len(proof), "RUP steps to contradiction")
