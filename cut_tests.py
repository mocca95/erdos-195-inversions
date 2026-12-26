"""Finite tests for cuts.tex, independent of the large-inversion certificate.

All AP tests inspect both orientations. Sizes below the hypotheses in the
paper are stress tests for individual identities and examples only.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd


def require(test, *context):
    if not test:
        raise AssertionError(context)


def check_constants():
    # Bound 2^(1/5), 3^(1/5) from above using exact fractions.
    a, b = F(1149, 1000), F(1246, 1000)
    require(a**5 > 2 and b**5 > 3)
    gamma = F(171, 512)*b
    require(2*(1-gamma)/a > F(1016, 1000) and 2*(1+gamma)+2 < 5)
    require(F(101, 100)**140 > 4)
    require(F(1,101) > F(19,2000))  # log(1+t) >= t/(1+t)
    require(1-F(840, 1024) > F(1,6))
    require(5*(300+F(2,1024))*F(1,10**12) < F(6,1000)/(2*1024**2))
    q = length = 1024
    for _ in range(24):
        require(length*6 > q and length > 420)
        if q >= 65536:
            require(19*((length-1)//3) >= q)
        length = 2*(length-420)
        q *= 2
    print("rational inequalities and 24 refinement stages OK")


def chord_tests():
    ok = 0
    for length in range(3, 10):
        edges = [(x, (x+y)//2, y) for x, y in combinations(range(length), 2)
                 if (x+y) % 2 == 0]
        for p in permutations(range(length)):
            if any(p[x] < p[z] < p[y] or p[y] < p[z] < p[x] for x, z, y in edges):
                continue
            for z in range(length):
                for d in range(1, min(z, length-1-z)+1, 2):
                    for y in (z-d, z+d):
                        require((p[z] < p[y]) == ((p[0] < p[1]) != bool(z % 2)))
                        ok += 1
    print("intact odd-chord comparisons checked =", ok)


def tree_tests():
    # A preference bit for every internal node down to (and including)
    # modulus H. Test all choices for H=4,8. The argument uses mod 2H.
    tests = [0, 0]
    for H in (4, 8):
        def leaves(mask, p, a):
            if p == 2*H:
                return [a]
            early = a + p*((mask >> (p-1+a)) & 1)
            late = (early+p) % (2*p)
            return leaves(mask, 2*p, early)+leaves(mask, 2*p, late)

        def separated(x, y, rank):
            # In the smallest common node, compare grandchildren.
            p = (x-y) & -(x-y)
            require(p < H)
            width = (2*H)//(4*p)
            return rank[y % (2*H)]//width >= rank[x % (2*H)]//width + 2

        for mask in range(1 << (2*H-1)):
            order = leaves(mask, 1, 0)
            rank = {x:i for i, x in enumerate(order)}
            for i in range(H):
                for j in range(i+2, H):
                    x, y = order[2*i], order[2*j]
                    # Last coarse leaf of the earlier half of this split.
                    split_size = 1 << (i ^ j).bit_length()
                    boundary = (i//split_size)*split_size + split_size//2
                    if i < boundary-1:
                        z = order[2*boundary-1]
                        require(separated(x, z, rank) and separated(2*y-z, y, rank))
                        tests[0] += 1
                    else:
                        z = order[2*boundary]
                        require(separated(x, 2*x-z, rank) and separated(z, y, rank))
                        tests[1] += 1
    print("comparisons through the two choices of intermediate leaf =", *tests)


def reflection_tests():
    count = 0

    def orders(a, p, q):
        if p == q:
            yield [a]
            return
        for left in orders(a, 2*p, q):
            for right in orders(a+p, 2*p, q):
                yield left+right
                yield right+left

    for q in (4, 8, 16):
        for row in orders(0, 1, q):
            rank = {x:i for i, x in enumerate(row)}
            for i in range(q-3):
                partners = [rank[(2*row[i]-row[j]) % q] for j in (i+2, i+3)]
                require(min(partners) > i and max(partners) >= i+2)
                count += 1
    print("pairs of possible successor indices checked =", count)


def charges():
    total = max_d = 0
    for q in (4, 8, 16):
        for v in (q, 2*q):
            for offset in (-257*v, 1):
                # Translate source class J to residue zero.
                H = 512*v
                dest = v-1
                by_c, by_d = Counter(), Counter()
                for b in range(-400*q, 401*q, q):
                    seen = 0
                    start = offset + (2*b-dest-offset) % v
                    for a in range(start, offset+H, v):
                        c, d = 2*b-a, 3*b-2*a
                        require(c % v == dest and d % q == (2*dest) % q)
                        by_c[c] += 1
                        by_d[d] += 1
                        seen += 1
                    require(seen == 512)
                    total += seen
                require(max(by_c.values()) <= H//(2*q))
                require(max(by_d.values()) <= 171)
                max_d = max(max_d, max(by_d.values()))
    require(max_d == 171)
    print("anchor charges checked =", total, "largest observed d multiplicity =", max_d)


def rank_order(M, group, reverse):
    bits = (2*M).bit_length()

    def key(x):
        value = int(format(x % (1 << bits), f'0{bits}b')[::-1], 2)
        return (group(x), -value if reverse(x) else value)

    return {x:i for i, x in enumerate(sorted(range(-M, M+1), key=key))}


def progressions(M, k):
    for step in range(1, 2*M//(k-1)+1):
        for x in range(-M, M-(k-1)*step+1):
            yield x, step
            yield x+(k-1)*step, -step


def five_blocks():
    print("five blocks: r M oriented_fours_tested ordered_fours long_tail_triples specified_family")
    for r in (1, 3, 7, 15, 31, 43):
        for N in (5*r, 6*r+1):
            M = 4*N
            def group(x):
                if x % 2 == 0:
                    return 1 if abs(x) <= 2*r else 4
                return 2 if abs(x) <= r else 3 if abs(x) > 3*r else 5
            p = rank_order(M, group, lambda x: group(x) >= 4)
            end = max(p[x] for x in range(-r, r+1))
            require(end+1 == 3*r+2)
            tests = count = family = 0
            for x, d in progressions(M, 4):
                tests += 1
                require(not p[x] < p[x+d] < p[x+2*d] < p[x+3*d], r, M, x, d)
            for x, d in progressions(M, 3):
                y = x+2*d
                found = end < p[x] < p[x+d] < p[y] and abs(d) > N
                count += found
                if 3*N < x <= 4*N and 2*r < y <= 3*r and x % 2 and (x+y) % 4 == 0:
                    require(found)
                    family += 1
            print(r, M, tests, 0, count, family)


def promotion():
    total = 0
    for r in range(7, 128, 2):
        s = r-(r-1) % 4
        for X in range(r+1, 4*r+1, 2):
            for u in range(1, r//3+1):
                y = 2*X+4-s
                b = (y+1)//2
                for early in (False, True):
                    def group(x):
                        if abs(x) <= u:
                            return 0
                        if x % 2 == 0:
                            return 1 if abs(x) <= X else 4
                        if abs(x) <= r:
                            return 2
                        require(x == y)
                        return 3 if early else 5
                    terms = [1,b,y,3*b-2] if early else [2*s-X-2,s,X+2,y]
                    require(max(map(abs, terms)) <= 3*X)
                    require(len({t-z for z,t in zip(terms, terms[1:])}) == 1)
                    require(all(group(z) < group(t) for z,t in zip(terms, terms[1:])))
                    total += 1
    print("early-core obstruction witnesses =", total)


def alternatives():
    print("small models: r binary_tail_triples binary_crossings ring_tail_triples ring_crossings")
    for r in (7, 15, 31, 63):
        M = 8*r
        core = list(range(-3, 4))
        prefix = core + [x for x in range(-r, r+1) if x not in core]
        binary = rank_order(M, lambda _: 0, lambda _: False)
        tail = [x for x in binary if abs(x) > r]
        rows = []
        for order in (tail, sorted(tail, key=lambda x: -abs(x) if abs(x) <= 5*r else 0)):
            p = {x:i for i, x in enumerate(prefix+order)}
            triples = sum(len(prefix) <= p[x] < p[x+d] < p[x+2*d]
                          for x, d in progressions(M, 3))
            cross = sum(len(prefix) <= p[2*b-a] < p[3*b-2*a]
                        for a in core for b in prefix[len(core):])
            rows.extend([triples, cross])
        require(rows[0] == rows[3] == 0 and min(rows[1:3]) > 0)
        print(r, *rows)


def sieve_tests():
    # Check the weighted multiplicities and the divisor count in small samples.
    total = 0
    for Q in range(3, 96):
        moduli = [q for q in range(Q, 2*Q) if gcd(q, 6) == 1]
        weights = Counter()
        for q in moduli:
            for j in range(1, q):
                weights[F(j, q)] += F(1, q)
        for t, w in weights.items():
            require(w <= F(3, t.denominator))
            total += 1
        for step in range(1, Q*12):
            require(sum(step % q == 0 for q in moduli) <= step//Q)
    print("distinct reduced fractions checked across windows =", total)


if __name__ == "__main__":
    check_constants()
    chord_tests()
    tree_tests()
    reflection_tests()
    charges()
    promotion()
    sieve_tests()
    five_blocks()
    alternatives()
