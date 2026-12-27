"""Exact finite controls for Long triples around a balanced centre.

No extrapolation from finite orders is needed in the proof.
"""
from itertools import permutations, product
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def inspect_examples():
    for mask in ("odd", "even"):
        tested3 = tested4 = 0
        for n in (10, 12, 16, 24, 32, 50, 82, 124, 160):
            def priority(x):
                if mask == "odd":
                    group = {(0, False): 0, (1, True): 1,
                             (0, True): 2, (1, False): 3}[x % 2, x % 3 == 0]
                else:
                    group = (1, 0, 1, 2)[x % 4]
                return group, tuple((x >> j) & 1 for j in range((4*n).bit_length()))

            m = 2*n
            seq = sorted(range(-m, m+1), key=priority)
            p = {x: j for j, x in enumerate(seq)}
            count = sum(p[x] < p[0] for x in range(-n+1, n, 2))
            assert n <= 4*count <= 3*n
            for a in range(-m, m+1):
                for d in range(1, (m-a)//2+1):
                    i, j, k = p[a], p[a+d], p[a+2*d]
                    if (mask == "odd") == bool(d % 2):
                        assert not (i < j < k or i > j > k)
                        tested3 += 1
                    if a+3*d <= m:
                        last = p[a+3*d]
                        assert not (i < j < k < last or i > j > k > last)
                        tested4 += 1
        print(mask, "step exclusion, triples tested", tested3,
              "all fours tested", tested4)


def balanced_scale():
    rng = Random(19527)
    checks = 0
    for radius in (13, 61, 190):
        for _ in range(60):
            seq = list(range(-radius, radius+1))
            rng.shuffle(seq)
            p = {x: j for j, x in enumerate(seq, 1)}
            for r in range(1, radius+1):
                b = max(range(-r, r+1), key=p.get)
                t = p[b]
                n = 2*r
                earlier = {x for x in seq[:t-1] if (x-b) % 2}
                value = sum(abs(x-b) <= n for x in earlier)
                assert 2*value >= n
                while 2*value > n:
                    value += int(b+n+1 in earlier) + int(b-n-1 in earlier)
                    n += 2
                assert 2*r <= n <= 2*t
                assert sum(abs(x-b) <= n for x in earlier) == n//2
                assert abs(b)+2*n <= 5*n//2
                checks += 1
    print("balanced radii checked", checks)


def alternation():
    cases = 0
    for length in range(1, 15):
        for bits in product(range(2), repeat=length):
            if any(bits[j] < bits[j+1] if j % 2 == 0 else bits[j] > bits[j+1]
                   for j in range(length-1)):
                continue
            extended = (0,) + bits + (0,)
            changes = sum(x != y for x, y in zip(extended, extended[1:]))
            assert changes <= 2*abs(sum(bits[::2])-sum(bits[1::2])) + 4
            cases += 1
    print("alternating cuts checked", cases)
    cases = 0
    for m in (3, 5, 7):
        for perm in permutations(range(m+1)):
            ends = perm[0], perm[-1]
            middle = perm[1:-1]
            if max(ends) >= min(middle) and min(ends) <= max(middle):
                continue
            assert any(a < b < c or a > b > c
                       for a, b, c in zip(perm, perm[1:], perm[2:]))
            cases += 1
    print("odd dilation endpoint patterns", cases)


def crossing():
    rng = Random(195)
    count = 0
    for n in (128, 256, 512):
        for early in (0, 1):
            for _ in range(25):
                def lane(s):
                    arr = list(range(1, n+1))
                    rng.shuffle(arr)
                    return sorted([s*x for x in arr], key=lambda x: (x % 2 != early) == (s == 1))

                left, right = lane(-1), lane(1)
                selector = [0]*n + [1]*n
                rng.shuffle(selector)
                pos = {((left if v else right).pop(0)): i for i,v in enumerate(selector)}
                triples = set()
                for b in range(n//8+1, n//4):
                    if b % 2 == early:
                        continue
                    for c in range(-n//4+1, -n//8):
                        if c % 2 != early:
                            continue
                        a, d = 2*b-c, 2*c-b
                        t = (a,b,c) if pos[b] < pos[c] else (d,c,b)
                        assert t not in triples and pos[t[0]] < pos[t[1]] < pos[t[2]]
                        assert abs(b-c) > n//4 and (b-c) % 2
                        triples.add(t)
                count += len(triples)
    print("opposite-ray triples checked", count)


if __name__ == "__main__":
    inspect_examples()
    balanced_scale()
    alternation()
    crossing()
