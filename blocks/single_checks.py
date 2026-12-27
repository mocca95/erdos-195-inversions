"""Arithmetic checks for single.md, using integer coordinates and no solver."""
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")


def between(low, high, scale, residue, modulus):
    # Strictly between low/scale and high/scale
    x = low//scale + 1
    x += (residue-x) % modulus
    assert low < x*scale < high
    return x


def witness(K, s, Q, bit):
    y = -s
    L = s-K
    mod = 4*Q
    assert 4096*Q < min(L,2*K-s)
    p = between(6*s+2*K-s,6*s+2*(2*K-s),12,bit*Q,mod)
    a, b, c = y+3*p, y+2*p, y+p
    assert Q < b < a < K and K < -3*c < 3*K
    lo, hi = L, 12*L
    bands = []
    m = 1
    while m <= K:
        if 32*m < hi and lo < 128*m:
            bands.append((32*m,128*m))
        m *= 100
    assert len(bands) <= 1
    if bands:
        m,n = bands[0]
        lo, hi = max([(lo,m),(n,hi)], key=lambda t:t[1]-t[0])
    assert 2*(hi-lo) >= L
    z = between(lo,hi,32,s+bit*Q,mod)
    m = 1
    while m <= K:
        assert not m < z <= 4*m
        assert not m < -c <= 4*m
        m *= 100
    r = s-z
    e, f, g = y+r, y+2*r, y+3*r
    assert Q < -e < K and K < f < g < 5*K
    assert a-b == b-c == c-y > 0
    assert e-y == f-e == g-f > 0
    assert all((u-y)%(2*Q) == Q for u in (a,c,e,g))
    assert all((u-y)%(2*Q) == 0 for u in (b,f))
    assert (c-e)%mod == 2*Q
    assert p%mod == bit*Q and r%mod == (4-bit)*Q
    return bool(bands)


def boundary():
    # Allow every residue of a possible stopping child in the smaller tests.
    trials = peak = 0
    for K in (100,10000,1000000,100000000):
        Q = 1
        while Q <= K:
            for a in range(min(2*Q,64)):
                def count(lo,hi):
                    return (hi-a)//(2*Q)-(lo-1-a)//(2*Q)
                n = count(K+1,K+4096*Q)+count(2*K-4096*Q,2*K)
                peak = max(peak,n)
                assert n <= 4098
                trials += 1
            Q *= 2
    print("Boundary counts, peak upper count:",trials,peak)


def main():
    rng = Random(1952)
    trials = crossed = 0
    for exponent in (4,5,8,11,15,20):
        K = 100**exponent
        for h in range(0,(K//8192).bit_length(),3):
            Q = 1 << h
            small = 4096*Q+1
            if 2*small > K:
                continue
            for L in [small,K-small,K//2]+[rng.randint(small,K-small) for _ in range(20)]:
                for bit in (1,3):
                    crossed += witness(K,K+L,Q,bit)
                    trials += 1
    print("Two-progression witnesses, bands intersecting search intervals:",
          trials,crossed)
    boundary()


if __name__ == "__main__":
    main()
