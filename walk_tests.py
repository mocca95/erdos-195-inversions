if not __debug__:
    raise SystemExit("Assertions are required. Run Python without -O or -OO.")

# Finite checks for walk.tex. Python 3.10+ and NumPy. These examples do not
# certify the asymptotic statements or estimate the required depth.
from collections import Counter
from itertools import combinations, product

import numpy as np


TOL = 1e-10


def check_edges():
    cases = good = bad = 0
    for B in (4, 5, 6):
        N = 4 * B
        for mask in range(1 << B):
            roots = [B + j for j in range(B) if mask >> j & 1]
            if len(roots) < 2:
                continue
            # Deeper generations always occur earlier. Test both directions
            # within levels and a third order that interleaves the families.
            for key in (lambda v: v, lambda v: -v, lambda v: (v % 4, -v)):
                grand = sorted((4*r+i for r in roots for i in range(4)), key=key)
                Y = set(grand[:len(grand)//8])
                free = [r for r in roots if not Y.intersection(range(4*r, 4*r+4))]
                assert 2 * len(free) >= len(roots)
                X = [4*r+i for r in free for i in (0, 1)]
                assert max(map(key, Y)) < min(map(key, X))
                steps = {(x+1)//2: x for x in X}
                assert len(steps) == len(X)
                assert set(steps) == {2*r+i for r in free for i in (0, 1)}
                for t, bit, w in product((0, B-1), (0, 1), (B, 2*B-1)):
                    x, u = w-t, t+bit
                    assert x > 0 and t-(2*w+bit) == -(2*x+u)
                    assert x+2*u-u == u-(-x) == (-x)-(t-(2*w+bit))
                seen = set()
                for k in range(2, 6):
                    block = 1 << k
                    occupied = {y*block+j for y in Y for j in range(block)}
                    assert occupied == {v for v in range(N*block, 2*N*block)
                                        if v >> k in Y}
                    for v, (h, x) in product(occupied, steps.items()):
                        if v-h not in occupied:
                            continue
                        z = 2*v-x
                        assert z == 2*(v-h) + x % 2 and z >> (k+1) in Y
                        if key(v) < key(v-h):
                            good += 1
                            continue
                        # The actual time keys use depth first, then key.
                        assert (-k-1, key(z)) < (-k, key(v-h)) < (-k, key(v)) < (0, key(x))
                        assert z-v == v-x >= 2*N
                        assert (z, v, x) not in seen
                        seen.add((z, v, x))
                        bad += 1
                cases += 1
    assert good and bad
    print(f"Forests={cases}, good edges={good}, distinct bad-edge triples={bad}")


def window_integral(Y, block, P, start, freq):
    # Rows are starting points, columns are frequencies. Integrate each
    # clipped interval exactly up to floating point error.
    out = np.zeros((len(start), len(freq)), complex)
    for y in Y:
        left = np.clip(block*y-start[:, None], 0, P) / P
        right = np.clip(block*(y+1)-start[:, None], 0, P) / P
        out += ((right-left) * np.sinc(freq*(right-left))
                * np.exp(-1j*np.pi*freq*(left+right)))
    return out


def check_windows():
    N, P = 12, 48
    Y = {12, 13, 16, 19, 20, 23}
    freq = np.arange(-P//2, P//2+1)  # Include both Nyquist representatives.
    factor = np.sinc(freq/P) * np.exp(-1j*np.pi*freq/P)
    assert np.min(abs(factor)) >= 2/np.pi - TOL
    tests = 0
    for k in range(2, 8):
        block = 1 << k
        b = np.arange(N*block, 2*N*block+1)
        f = np.isin((b[:, None]+np.arange(P))//block, list(Y))
        rounded = window_integral(Y, block, P, b, freq)
        expected = (np.fft.fft(f)/P)[:, freq % P] * factor
        assert np.max(abs(rounded-expected)) < TOL
        for shift in (1/8, 1/2, 127/128):
            raw = window_integral(Y, block, P, b+shift, freq)
            assert np.max(abs(raw-rounded)) <= shift*(1/block+2/P)+TOL
            tests += raw.size
    # Three middle terms, geometric tails bounded by 4/3 and 4/(3 pi^2).
    scales = 2.0 ** -np.arange(2, 40)
    nonzero = freq[freq != 0, None]
    for xi in (0, 1/P, -1/P, 1/3, -1/2, 2**15, -(2**20)):
        energy = np.sinc(scales*P*xi-nonzero)**2
        assert energy.sum(axis=1).max() < 5
    print(f"Rounded window coefficients={tests}, dyadic sums={7*len(nonzero)}")


def norm(matrix):
    return np.linalg.norm(matrix, ord=2)


def check_operators():
    cases = walks = hits = surviving_long = 0
    for P, S in ((16, (4, 5, 6, 7)), (24, (6, 7, 10, 11))):
        j = np.arange(P)
        basis = np.exp(2j*np.pi*np.outer(j, j)/P) / np.sqrt(P)
        T = np.mean([np.roll(np.eye(P), -h, axis=0) for h in S], axis=0)
        lam = np.mean(np.exp(2j*np.pi*np.outer(S, j)/P), axis=0)
        assert norm(T @ basis - basis * lam) < TOL
        assert abs(sum(abs(lam)**2) - P/len(S)) < TOL
        for f in (j % 2, (j % 5 < 3).astype(int), ((j*j+3*j+1) % 11 < 7).astype(int)):
            alpha = f.mean()
            M = np.diag(f)
            centered = M - alpha*np.eye(P)
            coeff = np.fft.fft(f-alpha)/P
            diff = (j[:, None]-j) % P
            assert norm(basis.conj().T @ centered @ basis - coeff[diff]) < TOL
            error = T @ centered @ T
            for tau in (0.17, 0.43, 0.81):
                heavy = abs(lam) >= tau
                Q = int(heavy.sum())
                assert Q*tau*tau <= P/len(S)+TOL
                frequencies = set(diff[heavy][:, heavy].flat) - {0}
                eps = max((abs(coeff[l]) for l in frequencies), default=0)
                H = (basis * (lam*heavy)) @ basis.conj().T
                assert norm(error-H @ centered @ H) <= 2*tau+TOL
                assert norm(H @ centered @ H) <= Q*eps+TOL
                assert norm(error) <= 2*tau+Q*eps+TOL
            # Bad edges are recorded only before the cyclic seam.
            rank = (5*j+3) % P
            bad = np.zeros((P, P), bool)
            for x, h in product(range(P), S):
                if x+h < P and f[x] and f[x+h] and rank[x] < rank[x+h]:
                    bad[x, x+h] = True
            W = T
            for d in range(1, 6):
                delta = W - alpha**(d-1)*np.linalg.matrix_power(T, d)
                telescope = np.zeros_like(T)
                for i in range(d-1):
                    telescope += (np.linalg.matrix_power(alpha*T, i) @ error
                                  @ np.linalg.matrix_power(M @ T, d-2-i))
                assert norm(delta-telescope) < TOL
                assert norm(delta) <= (d-1)*norm(error)+TOL
                # Count walks independently. The operator tests only interior
                # vertices. The union bound counts every visit to a bad edge.
                # Enumerate every (start, step sequence) as a row.
                steps = np.array(list(product(S, repeat=d)))
                shifts = np.column_stack((np.zeros(len(steps), int), steps.cumsum(axis=1)))
                raw = (j[:, None, None]+shifts).reshape(-1, d+1)
                path = raw % P
                visits = bad[path[:, :-1], path[:, 1:]].sum(axis=1)
                lost = np.count_nonzero(visits)
                assert lost <= visits.sum() == d*bad.sum()*len(S)**(d-1)
                first, last = path[:, 0], path[:, -1]
                interior = f[path[:, 1:-1]].all(axis=1)
                counts = np.zeros((P, P), dtype=int)
                np.add.at(counts, (first[interior], last[interior]), 1)
                assert np.max(abs(W-counts/len(S)**d)) < TOL
                valid = (visits == 0) & (raw[:, -1] < P) & f[path].all(axis=1)
                assert np.all(rank[last[valid]] < rank[first[valid]])
                if d > 1:
                    surviving_long += np.count_nonzero(valid)
                walks += len(path)
                hits += lost
                cases += 1
                W = W @ M @ T
    assert hits and surviving_long
    print(f"Operator products={cases}, walks={walks}, walks hitting bad edges={hits}")


def check_intervals():
    # Test the endpoints of the central convolution band, absence of wrap,
    # and multiplicities for several spacings. Use a descending order here.
    count = triples = 0
    for N, m, s in ((128, 5, 5), (256, 6, 7)):
        P = 10*(s+1)*m*N
        width = N//8
        S = np.arange(N//2, N)
        mu, var = S.mean(), S.var()
        # This particular contiguous step set allows direct convolution.
        # Index r of the array represents the sum d*min(S)+r.
        law = np.ones(len(S)) / len(S)
        powers = [np.array([1.0])]
        for _ in range((s-1)*m):
            powers.append(np.convolve(powers[-1], law))
        multiplicity = Counter()
        for spacing in range(int(m*mu-width/s), int(m*mu+width/s)+1):
            if abs(spacing-m*mu)*s > width:
                continue
            blocks = [range(i*spacing, i*spacing+width) for i in range(1, s+1)]
            assert blocks[-1][-1] + s*m*N < P
            for i, j in combinations(range(s), 2):
                d = (j-i)*m
                lo, hi = blocks[j][0]-blocks[i][-1], blocks[j][-1]-blocks[i][0]
                assert lo > 0 and max(abs(lo-d*mu), abs(hi-d*mu))**2 <= d*var
                shift = d*int(S[0])
                assert 0 <= lo-shift <= hi-shift < len(powers[d])
                assert powers[d][lo-shift:hi-shift+1].min() > 1/(2*N*np.sqrt(d))
                count += 1
            trim = (width+39)//40  # ceil(delta*width/20) for delta=1/2.
            kept = [set(sorted((x for x in block if x % 3), reverse=True)[trim:-trim])
                    for block in blocks]
            assert all(len(group)*10 >= width for group in kept)
            for offset in range(width):
                values = [block[offset] for block, group in zip(blocks, kept)
                          if block[offset] in group]
                for a, b, c in combinations(values, 3):
                    if c-b == b-a:
                        assert c-b >= N
                        multiplicity[c, b, a] += 1
        assert multiplicity and max(multiplicity.values()) <= s*s
        triples += len(multiplicity)
    print(f"Interval pairs={count}, distinct retained triples={triples}")


if __name__ == "__main__":
    check_edges()
    check_windows()
    check_operators()
    check_intervals()
