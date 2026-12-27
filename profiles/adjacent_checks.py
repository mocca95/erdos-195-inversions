"""Finite check for adjacent.md, with no numerical optimization."""
from itertools import permutations, product
import sys
if sys.version_info < (3,10) or not __debug__:
    raise SystemExit("Use Python >= 3.10 with assertions enabled.")


def asc(order, word):
    return all(order[a] < order[b] for a, b in zip(word, word[1:]))


def check():
    labels = range(6)
    paths = [tuple(a+i*d for i in range(4)) for a in labels
             for d in range(-5,6) if d and 0 <= a+3*d < 6]
    assert len(paths) == 6
    words = [(p,b) for p in paths for b in range(5)]
    # For every split, record all splits which cannot occur simultaneously.
    conflicts = []
    counts = [0,0]
    for i,(p,b) in enumerate(words):
        mask = 0
        for j,(q,c) in enumerate(words[:i]):
            if p==q and abs(b-c)==1:
                counts[0] += 1
            elif len((set(p[:b]) & set(q[c:])) | (set(p[b:]) & set(q[:c]))) >= 2:
                counts[1] += 1
            else:
                continue
            mask |= 1<<j
        conflicts.append(mask)
    orders = list(permutations(labels))
    left = [sum(1<<j for j,(p,b) in enumerate(words) if asc(o,p[:b])) for o in orders]
    right = [sum(1<<j for j,(p,b) in enumerate(words) if asc(o,p[b:])) for o in orders]
    valid = ruled = 0
    for i,L in enumerate(orders):
        for j,H in enumerate(orders):
            remaining = left[i] & right[j]
            while remaining:
                k = remaining.bit_length()-1
                remaining ^= 1<<k
                if conflicts[k] & remaining:
                    ruled += 1
                    break
            else:
                valid += 1
                for a,d in ((1,1),(4,-1)):
                    t = [a,a+d,a+2*d]
                    assert not asc(L,t) and not asc(H,t[::-1])
                assert not all(asc(L,(a,a+1)) and asc(H,(a,a+1)) for a in (0,2,4))
    assert ruled+valid == 720**2 and valid>0
    print("Pairs of strict orders =", ruled+valid)
    print("Forbidden pairs of splits, consecutive and complementary =", *counts)
    print("Order pairs surviving these necessary tests =", valid)
    print("Among survivors, violations of the four triple exclusions = 0")
    # Projections of the relation (1,-3,3,-1) on toy odd cyclic
    # groups with 3 invertible. This illustrates the Haar argument.
    checked = 0
    for p in (5,7,11,13):
        for h in range(p):
            sets = [set() for _ in range(4)]
            for a,b,c in product(range(p),repeat=3):
                path = (a,b,c,(a-3*b+3*c+h)%p)
                for i in range(4):
                    sets[i].add(path[:i]+path[i+1:])
            assert all(len(s)==p**3 for s in sets)
            checked += len(sets)
    print("Bijective three-coordinate projections in finite examples =", checked)


if __name__ == "__main__":
    check()
