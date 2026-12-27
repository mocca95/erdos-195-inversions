# A Fourier obstruction at every interior cut

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Suppose a bijection from the natural numbers onto the integers contains no four-term arithmetic progression in occurrence order, allowing either sign of the nonzero step. Fix $0<c<1/2$. In the order restricted to $[-N,N]$, consider all initial segments $L$ containing a fraction $a$ of the labels with $c\le a\le1-c$.

**Theorem.** There is an $\eta>0$ such that at infinitely many radii $N=3^j$, every one of these initial segments satisfies

$$
\sup_{\xi\in\mathbb R}
\left|\sum_{n=-N}^N (1_L(n)-a)\exp(2\pi i \xi n)\right|\ \ge\ \eta(2N+1).
$$

The radii work simultaneously for all the cuts. The frequency may depend on the cut. The proof allows $\eta$ to depend on $c$ and the listing. The same assertion holds in any fixed affine copy in its own coordinates, by restriction. The subsequences for different copies need not coincide.

## Proof and example

1. [Finite classification](classification.md). A cut with small Fourier coefficients splits the order into two parts. At each fixed depth, deleting a vanishing fraction of labels makes those parts follow opposite orders of the binary residue tree. The inputs include the [previous rank paper](../output/pdf/choices.pdf) and [parity separation](../output/pdf/centre.pdf).
2. [Overlaps and pair tests](triadic.md). The tree stabilizes in overlapping windows. A label in the wrong position violates a test involving only two other labels at a time. This already rules out a square-summable sequence of normalized discrepancies. The last subsection on moving anchors is optional.
3. [Main proof](frozen.md). Choosing a single initial profile confines the possible downward changes at all subsequent scales to a common small set, for as long as the profiles stay close. A first-exit argument ensures that they stay close forever. This contradicts Fourier uniformity.
4. [An example with few fours through every label](barrier.md). In one genuine listing the middle cut is Fourier-uniform at every large radius, while the maximum number of ordered fours through a label in the window is $o(N)$. Some fixed label nevertheless starts infinitely many fours.

Run `make profiles` from the repository root with Python 3.10 or later. The [checks](profile_checks.py) use the standard library. The [expected output](profile_checks.txt) concerns the discrete identities behind the argument. The proof of the asymptotic statements is analytic.

## Allowing nonconstant comparison functions

[The five-sixths extension](box.md) gives a separate result for arbitrary cuts. At infinitely many common triadic radii each cut can be tested by a bounded number of frequencies. On taking the positive part of a real trigonometric polynomial with coefficient mass at most one, a positive fraction of the window remains by weight and one side carries at least $5/6-\epsilon$ of the total weight. The bounds depend on the listing and $\epsilon$, and the weight may vary with the cut. The [checks](box_checks.py) include all pairs of orders on six labels and run as part of the same target.

[The adjacent splits argument](adjacent.md) removes the restriction $\delta>1/6$. For every fixed $\epsilon>0$ the guaranteed weight fraction can be taken to be **at least $1-\epsilon$**. The weight may depend on the cut, and its permitted complexity and lower bound on the mean may depend on $\epsilon$ and the listing. The key is to add two four-term counts which differ only in the choice at one site, then use independence on the other three sites. [Additional checks](adjacent_checks.py) test all pairs of orders under the new necessary conditions.

## Two separated intervals of ranks

[The fixed mass theorem](separated.md) gives a single subsequence of radii and $0<a<b<1$ on which two trigonometric polynomials with values in $[0,1]$ concentrate on ranks at most $a$ and at least $b$, respectively. Both means stay bounded below independently of the accuracy. The number of terms and the bound on coefficient mass may depend on the accuracy. [Finite checks](separated_checks.py) cover the comparison of cuts and the probability bounds.

[The pattern theorem](patterns.md) concerns individual cuts of finite orders with few ordered fours. If a single bounded-complexity trigonometric polynomial cannot approximate the cut to a given accuracy, then all sixteen permutations apart from rotations of $1234$ and $4321$ occur on a positive proportion of progressions across it, for each split into one, two or three early terms. [Finite checks](patterns_checks.py) test the four windows and the ternary example.

## Remaining question

This condition leaves open the case of a listing with large coefficients at those radii. To decide between three and four one must still construct an avoiding listing or prove that none exists. The example explains why uniformly small counts through individual labels alone cannot settle the issue.

OpenAI Codex developed the proofs, code and text for this project, with adversarial checks by separate Codex agents. No human peer review or formal verification is claimed.
