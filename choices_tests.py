"""Exact finite checks for choices.tex. Run with Python 3.10+.

The cyclic groups below test identities only. They do not model the
connectedness assumption in the four-colour lower bound.
"""
import sys
from itertools import product

if not __debug__ or sys.version_info < (3, 10):
    raise SystemExit("Use Python 3.10 or later without -O or -OO.")


def autocorrelation(a):
    """Coefficients of A(z) A(1/z) at nonnegative lags, for sign sequences."""
    assert all(x in (-1, 1) for x in a)
    bits = int("".join("1" if x == 1 else "0" for x in a), 2)
    # Each disagreement in the overlap subtracts two from the all-ones sum.
    n = len(a)
    ans = []
    for d in range(n):
        mismatches = (bits ^ (bits >> d)) & ((1 << (n - d)) - 1)
        ans.append(n - d - 2 * mismatches.bit_count())
    return ans


def check_order(signs):
    n = len(signs)
    labels = range(1, n + 1)
    assert set(signs) == {-1, 1} and sum(signs) == 0
    # Compare the low bits of the labels themselves, zero first.
    bits = range(n.bit_length() - 1)
    binary = sorted(labels, key=lambda x: tuple((x >> j) & 1 for j in bits))
    order = [x for x in binary if signs[x - 1] == 1]
    order += [x for x in reversed(binary) if signs[x - 1] == -1]
    assert sorted(order) == list(labels)
    rank = [0] * (n + 1)
    for i, x in enumerate(order, 1):
        rank[x] = i
        assert 2 * (i <= n // 2) - 1 == signs[x - 1]
    checked = 0
    for d in range(1, (n - 1) // 3 + 1):
        for x in range(1, n - 3 * d + 1):
            a, b, c, e = rank[x], rank[x + d], rank[x + 2 * d], rank[x + 3 * d]
            assert not (a < b < c < e or a > b > c > e), (n, x, d)
            checked += 1
    return checked


def check_family(max_k):
    p = q = [1]
    fours = 0
    for k in range(max_k + 1):
        h = 2 ** k
        assert len(p) == len(q) == h
        # Coefficients of z(1-z^h)P_k starting at degree one.
        signs = p + [-x for x in p]
        fours += check_order(signs)
        pp, qq = autocorrelation(p), autocorrelation(q)
        assert [x + y for x, y in zip(pp, qq)] == [2 * h] + [0] * (h - 1)

        # |sum epsilon_n z^n|^2 = (2-z^h-z^(-h)) |P_k(z)|^2 on the circle.
        # All Laurent products here are symmetric in the lag.
        def coeff(d):
            return pp[abs(d)] if abs(d) < h else 0

        assert autocorrelation(signs) == [
            2 * coeff(d) - coeff(d - h) - coeff(d + h) for d in range(2 * h)
        ]
        p, q = p + q, p + [-x for x in q]
    print(f"Rudin-Shapiro orders and Laurent products, k = 0..{max_k}, N = 2..{2*h}")
    print(f"positive-step arithmetic fours checked in both orientations = {fours}")
    print("monotone fours = 0")


def forms(v):
    return [t for m in v[:2] for n in v[2:] for t in (2*m - n, 2*n - m)]


def check_polarization():
    basis = [[int(i == j) for j in range(4)] for i in range(4)]
    assert forms([1] * 4) == [1] * 8
    for a, b in product(range(2), repeat=2):
        u, v = basis[a], basis[2 + b]
        uv = [x + y for x, y in zip(u, v)]
        mixed = [s*s - x*x - y*y for s, x, y in zip(forms(uv), forms(u), forms(v))]
        expected = [0] * 8
        i = 2 * (2*a + b)
        expected[i:i + 2] = [-4, -4]
        assert mixed == expected
    print("mixed coefficients of the eight squared forms = 4 isolated pairs")


def convolve(f, g):
    q = len(f)
    return [sum(f[x] * g[(t - x) % q] for x in range(q)) for t in range(q)]


def check_cyclic(A, L, R, C):
    # Integer weights throughout. Clear all common denominators in the counts.
    q = len(A)
    G = range(q)
    assert len({sum(row) for row in zip(A, L, R, C)}) == 1
    direct = sum(A[u] * L[(u + d) % q] * R[(u + 2*d + h) % q] * C[(u + 3*d + 3*h) % q]
                 for u, d, h in product(G, repeat=3))

    # Push the middle weights forward under -3 and +3, then reflect C.
    left, right = [0] * q, [0] * q
    for x in G:
        left[(-3*x) % q] += L[x]
        right[(3*x) % q] += R[x]
    assert convolve(convolve(A, left), convolve(right, [C[-x] for x in G]))[0] == direct

    # Coefficients of A_hat(j) C_hat(-j) in powers of a primitive q-th
    # root of unity, with both transforms unnormalized.
    paired = [[0] * q for j in G]
    for j, u, v in product(G, repeat=3):
        paired[j][j * (v - u) % q] += A[u] * C[v]
    spectrum = []
    for d in G:
        # Synthesize with phase +3jd, d=y-z. For prime q, a rational polynomial
        # of degree < q vanishes at this root iff its coefficients are equal.
        coeffs = [0] * q
        for j, r in product(G, repeat=2):
            coeffs[(r + 3*j*d) % q] += paired[j][r]
        assert len(set(coeffs[1:])) == 1
        spectrum.append(coeffs[0] - coeffs[1])
    count = 0
    for y, z in product(G, repeat=2):
        kernel = sum(A[u] * C[(u - 3*y + 3*z) % q] for u in G)
        assert spectrum[(y - z) % q] == q * kernel, (q, y, z)
        count += L[y] * R[z] * kernel
    assert count == direct


def check_counts():
    primes = (5, 7, 11, 13, 17, 19, 23, 29, 31)
    for q in primes:
        # One hard partition and one asymmetric partition with denominator 32.
        check_cyclic(*[[int(x % 4 == j) for x in range(q)] for j in range(4)])
        rows = []
        for x in range(q):
            a, l, r = (x*x + 2) % 9, (x + 4) % 11, (3*x + 1) % 10
            rows.append((a, l, r, 32 - a - l - r))
        check_cyclic(*zip(*rows))
    print(f"cyclic four-colour counts and convolutions = {2 * len(primes)}")
    print(f"paired-frequency kernel evaluations = {2 * sum(q*q for q in primes)}")


if __name__ == "__main__":
    check_family(11)
    check_polarization()
    check_counts()
