# Erdős problem 195

## Long triples at almost every numerical centre

**Tony Montero Canete · 27 December 2026 · Partial result**

[Theorem and proof](outward/pivots.md) · [Alternating sums in occurrence order](outward/sums.md) · [Finite checks](outward/sums_checks.py)

In **any** listing of the positive integers, fix a fraction $\delta>0$ and any number $B$ of triples. For every sufficiently large $N$, at least $(1-\delta)N$ labels $b$ in $[1,N]$ occur as the middle term of at least $B$ arithmetic triples of step magnitude $\ge c_\delta N$. Both endpoints are positive and smaller than $2b$. The signs are counted together. For a hypothetical four-free listing of the integers every such triple forces a further comparison. We also obtain bounds with prescribed residues of the step.

## One order admits every finite addition but fails for the entire negative ray

**Tony Montero Canete · 27 December 2026 · Partial results**

[Main result](blocks/tree.md) · [Paired construction](blocks/finite.md) · [Finite tests](blocks/tree_checks.py) · [Research log in Spanish](RESEARCH.md)

There is a four-free listing of the nonnegative integers to which **any finite set of negatives** can be added as one block at any sufficiently late cut. Even the orders within those blocks can be chosen consistently. Yet **no** four-free listing of the integers can preserve that order on the nonnegative integers. Two progressions force a comparison at each edge of a tree, producing an infinite descent in the positions. The full problem for arbitrary listings remains open.

For this same order a comeagre family of subsets can be added, while an independent random subset of any fixed positive selection probability almost surely cannot. On the tree vertices the addable sets form a $G_\delta$ that is not $F_\sigma$. A finite-witness criterion gives a continuous choice of a listing there. A separate construction prescribes exactly which negatives are individually addable, with all finite subsets of them jointly addable.

[How long can the intact intervals be?](blocks/windows.md) strengthens the density-one maximal construction below. For every prescribed positive $h(n)=o(n)$ one can keep runs of consecutive negative magnitudes of length $\omega(h(\lfloor u\rfloor))$ inside **every** large $(u,\lambda u]$ for every fixed $\lambda>5/4$. The same listing also keeps the uniform sparsity of the omissions. The endpoint $5/4$ comes from a necessary gap in one residue class for this construction.

## Outward triples and fixed initial segments

[Window theorem and cut lemma](outward/README.md) · [Bounded anchors](outward/anchors.md) · [Finite tests](outward/outward_checks.py)

For every large prescribed length $M$, in any four-free listing of the positive integers, one of three specified dyadic windows at the first time a window is half filled has $\gg M^2$ outward triples of step $\gg M$ in its own coordinates. For a fixed listing, along scales with $o(N^2)$ inward triples on $[1,N]$, the outward triples there are sparse as well. The distinction between fixed rays and changing windows is essential.

Run `make blocks-tests outward-tests` with Python 3.10+ and assertions enabled. The latter target verifies the finite proof used in the cut lemma. All the above arguments are in the linked Markdown notes.

## An order with no possible single insertion

**Tony Montero Canete · 27 December 2026 · Partial result**

[Proof of maximality](blocks/maximal.md) · [The ray construction](blocks/ray.md) · [Tests](blocks/ray_checks.py)

There is a four-free listing of a subset of the integers of density one containing all nonnegatives, with infinitely many negative integers missing. **Every single missing label** creates an ordered four wherever it is inserted, even after deleting all the other negatives. We can make the missing set as sparse in all translated intervals as in the result below. Six positive sites provide infinitely many disjoint witnesses for each missing label, even in each prescribed residue class containing it. We can also construct a four-free permutation of the naturals in which precisely a given finite set of negatives is addable. These results concern particular orders. The full problem remains open.

## A listing with a thin set of final pairs

**Tony Montero Canete · 27 December 2026 · Partial result**

[Construction and proof](blocks/README.md) · [Local obstruction](blocks/interleave.md) · [Tests](blocks/checks.py) · [Output](blocks/checks.txt)

For any positive decreasing $e(n)\to0$ with $ne(n)$ nondecreasing and $\sum e(n)/n=\infty$, we give a one-sided listing of **all** integers where every ordered four has negative step and its last two terms belong to one set $D$ of negatives. Uniformly over intervals of $n$ consecutive integers, the maximum number of members of $D$ in the interval is $o(ne(n))$. In particular the listing becomes four-free on deleting $D$.

There is no ordered five. The fours stay in disjoint finite sets and their first differing binary digit can be prescribed in the sense of the theorem. Nevertheless, for this listing any deletion meeting all fours must have divergent reciprocal sum on the negative part of every residue class. [No reinsertion of the deleted negatives](blocks/relocation.md) into the resulting four-free order can avoid four. This allows arbitrary new positions for the deleted labels. The same obstruction applies to the explicit density-one orders of [Prizmic, Section 5](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf) with the cutoffs in his proof of Theorem 1. The proof uses [eighteen progressions on 43 labels](blocks/relocation.md#1-a-finite-obstruction). [Two progressions suffice](blocks/single.md) to exclude even a single insertion for all but logarithmically many missing labels in the range $K<|y|\le 2K$ of each positive stage class in that construction. A separate [local rearrangement obstruction](blocks/repair.md) handles changes of the order inside each finite component. The proof adapts work of Prizmic and draws on the setting of Ledesma Márquez. It does not settle whether a different listing can avoid four.

Run `make blocks-tests` with Python 3.10 or later. These notes are in Markdown. The finite checks are separate from the proofs except for the [certificate for three intervals with fixed preferences](blocks/short.md), which has a standalone checker.

## A Fourier obstruction at every interior cut

**Tony Montero Canete · 27 December 2026 · Partial result**

[Note and proof guide](profiles/README.md) · [Classification](profiles/classification.md) · [Pair tests](profiles/triadic.md) · [Main proof](profiles/frozen.md) · [Example](profiles/barrier.md) · [Checks](profiles/profile_checks.py)

In any hypothetical avoiding listing, at infinitely many radii $N=3^j$ **every** initial segment of the order on $[-N,N]$ with density in a fixed interval $[c,1-c]$, $0<c<1/2$, has a centered Fourier sum of size at least $\eta(2N+1)$ for some frequency. The same positive $\eta$ works for all those cuts and radii but may depend on the listing and $c$. The proof uses the finite past of each label and a common exceptional set over an arbitrarily long sequence of scales.

A listing with uniformly sublinear counts through each label can have Fourier-uniform middle cuts at all large radii. Its ideal two-block order avoids four exactly, but some labels then have infinitely many predecessors. The problem remains open.

[A weighted density obstruction at five sixths](profiles/box.md) extends the method to comparison functions with values in $[\delta,1-\delta]$ for every $1/6<\delta<1/2$. It uses a lemma on six ordered labels. A direct [enumeration](profiles/box_checks.py) tests all 518,400 pairs of orders.

[Almost all the weight on one side of a cut](profiles/adjacent.md) gives the result for every $0<\delta<1/2$. For any fixed $\epsilon>0$, at infinitely many common radii, each cut admits a weight of bounded complexity putting at least $1-\epsilon$ of its mass on one side. The weight can depend on the cut. This uses a strengthened six-label argument and the projection of the vertical progression law onto three coordinates.

[Two separated intervals of ranks](profiles/separated.md) gives one sequence of triadic radii and two weights of mean bounded away from zero independently of accuracy. One concentrates on early ranks and the other on late ranks with a fixed positive gap. [Sixteen patterns forced by a cut](profiles/patterns.md) gives a finite alternative. Unless the initial segment is approximated in mean by a single trigonometric polynomial, all sixteen noncyclically monotone patterns occur frequently for each of the three ways to split their ranks at the cut.

Run `make profiles` with Python 3.10 or later. These notes are in Markdown. The proofs use the rank and parity results below.

## Two possible ranks from linear phases

**Tony Montero Canete · 27 December 2026 · Partial result**

[Manuscript](output/pdf/choices.pdf) · [LaTeX](choices.tex) · [Tests](choices_tests.py) · [Output](choices_checks.txt) · [Spanish research log](RESEARCH.md)

In any order of $[N]$ with few ordered arithmetic fours, two real trigonometric polynomials suffice to approximate almost all normalized positions. For each fixed tolerance, their number of frequencies and the sum of absolute coefficients are bounded independently of $N$. The choice of which polynomial to use may depend arbitrarily on the label. An explicit family built from Ho's two binary orders and the Rudin–Shapiro signs shows why one polynomial need not suffice.

Also, the first third or the first two thirds of the order must have a large Fourier coefficient after centering. Both conditions apply inside every long arithmetic progression in a hypothetical avoiding listing of all integers. The question of existence of such a listing remains open.

Run `make choices` with Python 3.10+ and pdfLaTeX. The integer tests require only the standard library. The asymptotic proofs use the arithmetic regularity and counting lemmas of Green and Tao and Tao's inverse theorem for Kneser's inequality.

## A uniform obstruction to two dilations

**Tony Montero Canete · 27 December 2026 · Partial result**

[Manuscript](output/pdf/uniform.pdf) · [LaTeX](uniform.tex) · [Transition rules](uniform_rules.txt) · [Integer check](uniform_rules.py) · [Additional tests](uniform_tests.py) · [Output](uniform_checks.txt) · [Spanish research log](RESEARCH.md)

There are absolute constants $C=2^D$ and $c>0$ such that in **every** order on the integers in $[A,CA)$, for every positive integer $A$, at least one of the following holds.

* There are at least $cA^2$ arithmetic progressions of four terms in occurrence order, counting both signs of the step.
* There are at least $cA$ pairs $(x,i)$ with $i$ equal to 0 or 1 for which $x$ occurs **before** its child $2x+i$ and both are present.

Consequently, a listing of all integers avoiding four must violate linearly many of the two-anchor requirements in Section 1 on every such scale and in every affine copy. Whether this can be done simultaneously remains open. The proof gives no useful numerical value for $C$. Section 8 explains why testing a fixed number of labels cannot give a uniform contradiction.

Run `make uniform` with Python 3.10+ and pdfLaTeX. The Python checks use only the standard library and are separate from the proof. The previous note supplies a different bound for a positive fraction of trees and the exact threshold for lower endpoint 2.

## Two consecutive anchors and descending triples

**Tony Montero Canete · 27 December 2026 · Partial result**

[Manuscript](output/pdf/walk.pdf) · [LaTeX](walk.tex) · [Tests](walk_tests.py) · [Output](walk_checks.txt) · [Verifier](certify.py) · [Certificate](two.rup) · [Witness](two49.txt) · [Research log in Spanish](RESEARCH.md)

Consider an order of the integers in $[A,2^D A)$ that puts each child $2x,2x+1$ before its parent $x$ when present.

* For any fixed number of consecutive segments in occurrence order, a fixed depth independent of $A$ forces at least $cA^2$ descending arithmetic triples of step magnitude at least $A$, each inside one segment. It suffices to impose the comparisons on the descendant trees of a fixed positive fraction of the roots in $[A,2A)$.
* On $[2,M]$ with both child comparisons, the least endpoint forcing an ordered four is exactly 50. In particular a listing of all integers avoiding four cannot place every label in $[2,26]$ before both 0 and 1 and both of these before all of $[-25,-2]$. It remains open whether every listing forces four.

Run `make walk` with Python 3.10+, NumPy and pdfLaTeX. For the computer-assisted proof alone, run `make walk-cert` with Python and its standard library. The verifier regenerates the axioms, checks the witness and replays all 165 proof lines. The optional discovery command `python3 -B certify.py discover` uses CaDiCaL through python-sat 1.9.dev27 and writes separate files. The distributed proof was shortened with drat-trim. The analytic theorem is independent of the computer-assisted proof and the numerical tests.

The preceding manuscript on balanced centres received submission reference 866F5A.

## Long triples around a balanced centre

**Tony Montero Canete · 27 December 2026 · Partial result**

[Manuscript](output/pdf/centre.pdf) · [LaTeX](centre.tex) · [Finite tests](centre_tests.py) · [Output](centre_checks.txt) · [Prefix tests](opposing_tests.py) · [Output](opposing_checks.txt) · [Research log in Spanish](RESEARCH.md)

The full [problem](https://erdosproblemaday.com/problem/195) remains open. Suppose a one-sided listing of the integers avoids ordered four-term arithmetic progressions. Let $T(r)$ be the time to cover $[-r,r]$.

* For every sufficiently large integer $r$ some $5r\le R\le 5T(r)$ has at least $cR^2$ ordered triples inside $[-R,R]$ with step $d$ satisfying $|d|\ge cR$ and $4\nmid d$, for an absolute $c>0$. No growth bound on $T$ is needed. The finite theorem starts from one label with a balanced position among neighbours of the other parity.
* If each ray separately has $o(N^2)$ triples up to magnitude $N$, each follows a fixed binary order at every fixed depth after deleting $o(N)$ exceptions. Under avoidance the two orders must prefer opposite children at every node. In this case there are quadratically many long triples crossing zero at every sufficiently large radius.
* Independently, Theorem 5 counts the pairs that force comparisons in opposite directions between two residue classes on one ray, under a nonconcentration hypothesis. These comparisons need not form a cycle.

Run `make centre` with Python 3.10+, NumPy and pdfLaTeX. The two test files reproduce finite checks only. The proofs do not depend on them. This target is separate from `make all` so that the previous four papers still build without NumPy.

The preceding manuscript on reflections received submission reference NNCM7G.


## Reflections and rank distributions

**Tony Montero Canete · 26 December 2026 · Partial result**

[Manuscript](output/pdf/reflection.pdf) · [LaTeX](reflection.tex) · [Checks](reflection_tests.py) · [Output](reflection_checks.txt) · [Finite order](strip24.txt) · [Research log in Spanish](RESEARCH.md)

[Problem 195](https://erdosproblemaday.com/problem/195) asks for the length of the longest monotone arithmetic progression guaranteed as a subsequence in every one-sided list of all integers. The answer is either three or four. This paper gives necessary conditions for avoiding four. The question remains open.

* **Every sufficiently distant window.** Suppose a listing avoids four. Fix $m\ge 10^{20}$ and consider intervals of radii $5m,m,5m$ around $n,2n,3n$, respectively. For every sufficiently large $n$, just before some visit to the middle interval, a more distant set must be ahead of a nearer one by at least $10^{-20}$ in fraction visited. Theorem 1 specifies the sets, including a parity choice in the first interval. The result also applies inside any fixed affine copy of the integers. No bound on time to cover a given interval is assumed.
* **Every sufficiently late prefix.** Theorem 2 gives an aggregate lower bound approaching one sixth of the number of visits on either ray. The time of comparison can depend on the block. The finite examples in Section 3 explain the importance of this freedom.
* **Near an interval cut.** Theorem 3 derives a binary order at each fixed depth, up to a subsequence and a vanishing fraction of errors, from spatial uniformity of internal ranks and a one-sided triple count. Corollary 4 rules out several forms of uniformity near a prefix that differs from $[-N,N]$ in $o(N)$ places.

Section 7 explains the gap. A listing with infinitely many ordered fours can satisfy both fixed-width discrepancy conclusions and have no such interval cuts.

Run `make reflection` with Python 3.10+ and pdfLaTeX. The proofs are independent of computation. `make reflection-tests` reproduces the controls, including all 6,112 progressions in both directions in the supplied order of $[-96,96]$. The first 49 entries form $[-24,24]$. This finite compatibility test gives no extension to an infinite order.

The preceding manuscript on nested cuts received submission reference BEJGCE. It is a separate result.

## Two nested cuts and a change of scale

**Tony Montero Canete · 26 December 2026 · Partial result**

[Manuscript](output/pdf/nested.pdf) · [LaTeX](nested.tex) · [Certificate](nested.rup.gz) · [Python replay](nested_verify.py) · [C++ replay](nested_resolve.cpp) · [Research log in Spanish](RESEARCH.md)

Does every one-sided list of all integers contain an increasing or decreasing arithmetic progression of length four in occurrence order? [Problem 195](https://erdosproblemaday.com/problem/195) remains open.

Suppose a listing avoids four. If two initial segments consist exactly of the integers in $[-s,s]$ and $[-R,R]$, with $R>s$ and $s$ sufficiently large, then $R \ge 28\lfloor s/3\rfloor$. Theorem 1 gives a tradeoff between errors in the two sets and the number of ordered progressions of length four. The proof transfers a certified finite obstruction by affine copies. Theorem 10 gives a limitation. On any set of at most $m$ labels one can respect a chain of cuts with successive radius ratios at least $2^{m-1}$ and still avoid four. A test of bounded size therefore cannot work for all ratios.

Theorem 4 uses a separate argument on a ray. If halving the range of magnitudes and recomputing ranks asymptotically preserves all normalized rectangle counts, then avoidance forces superlinear covering time. Proposition 9 constructs a listing with subquadratically many ordered triples in symmetric windows and infinitely many ordered fours.

Run `make nested` from the repository root with Python 3.10+, gzip, a C++17 compiler and pdfLaTeX. The individual steps are as follows.

- `make nested-cert` checks Lemma 3 by forward unit propagation and reverse resolution. No SAT solver is needed. The certificate has SHA-256 `92fa556c111880bda0843c9226df6ef583289e5dbbda480e80290a3ca2dbf7c6`. Both checkers accept 27,938 sources and 30,748 derived lines, ending in the empty clause.
- `make nested-tests` compares [finite controls](nested_tests.py) with [recorded output](nested_checks.txt), including seven corruptions rejected by both checkers. These experiments do not establish the asymptotic statements.
- `make nested-paper` rebuilds the eight-page paper. Theorems 4 and 10 and Proposition 9 are independent of the certificate. No result from either previous manuscript is required.

To repeat the optional discovery step, use `python-sat==1.9.dev27` and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985) on the path. From the repository root, run the following in a POSIX shell. Different solver builds may change the output or exceed the search budget.

```sh
make build/nested_resolve
mkdir -p build/rediscover
cd build/rediscover
python3 -B ../../discovery/nested_find.py
drat-trim nested.cnf nested.drat -L nested.lrat -U -w
python3 -B ../../discovery/nested_compact.py
python3 -B -O ../../nested_verify.py nested.rup.gz
gzip -dc nested.rup.gz | ../nested_resolve
```

See the [earlier review of the single-cut paper](https://erdosproblemaday.com/submission/25s5dg) for the scope of its PARTIAL verdict.

## Long steps beyond a finite cut

**Tony Montero Canete · 26 December 2026 · Partial result**

[Manuscript](output/pdf/cuts.pdf) · [LaTeX](cuts.tex) · [Tests](cut_tests.py) · [Recorded output](cut_checks.txt) · [Research log in Spanish](RESEARCH.md)

Suppose a prefix of $O(r)$ distinct integers covers $[-r,r]$, and a sufficiently long fixed interval there occurs among the first $o(r)$ entries. In any continuation on the unused points of a sufficiently large linear window, either there are $\Omega(r)$ crossing fours with pairwise disjoint last three terms or the tail contains $\Omega(r^2)$ ordered triples with absolute step $\Omega(r)$. Both signs are counted. Theorem 1 gives the bound for arbitrary prefix lengths. The argument uses a large sieve estimate, two comparisons by reflection and a count across successive powers of two. It builds on [López Sanz](https://github.com/llopez-s/erdos-195-finite-cuts/blob/117e86e34bdf0d7450e4880d80aade58e8456172/note.md).

The final section constructs finite orders with many long triples and no four, then exhibits a forced four when an early interval is inserted under the stated block restrictions. The full problem remains open.

Run `make cuts` with Python 3.10+ and pdfLaTeX. The argument in this note is mathematical and independent of the earlier certificate. The finite computations test identities and examples. Run `make cut-tests` for just these computations. The [earlier submission](https://erdosproblemaday.com/submission/yfgd3e) was marked VERIFIED for its inversion theorem and finite lemma. That verdict applies only to the earlier work.

## Large inversions in orderings of the integers

**Tony Montero Canete · 24 December 2026 · Partial result on Erdős problem 195**

[Manuscript](output/pdf/paper.pdf) · [LaTeX](paper.tex) · [Proof certificate](pivot.rup.gz) · [Research log in Spanish](RESEARCH.md)

Does every one-sided list of all integers contain a four-term arithmetic progression in occurrence order, with either sign of the step? [The question](https://erdosproblemaday.com/problem/195) remains open.

## What is proved

There are constants $c,\eta>0$ and $\lambda>131/26$ such that in every ordering of the integers from $-N$ to $N$, for all sufficiently large $N$, the following two counts sum to at least $cN^2$.

- Progressions $a,a+d,a+2d,a+3d$ occurring in this order, with $d\ne0$.
- Pairs $(x,y)$ with $y$ before $x$, $|x|\ge\eta N$ and $|y|>\lambda |x|$.

In particular, a listing satisfying $|y|\le (131/26)|x|+C$ whenever $y$ precedes $x$ has quadratically many ordered progressions. [Alex Lopez, Theorem L2](https://github.com/Alex-lop/erdos-195-197-paper) reports an obstruction at $9/2$, including a same-sign version. Our theorem at the higher constant assumes bounds on all pairs. It does not raise the same-sign constant.

Theorem 5 gives a sufficient condition for extracting a genuinely avoiding enumeration from a ranking with few progressions. Theorem 6 constructs listings that avoid five and have finitely many fours at each fixed 2-adic valuation of the step, with an arbitrarily slowly growing upper bound on the lag ratio. Proposition 7 shows why those listings fail the extraction condition.

## Independent replay

From this directory, the following commands check the finite lemma. Neither requires a SAT solver, network access or packages installed from a registry.

```sh
python3 -B -O verify.py pivot.rup.gz
make independent
```

The first command needs Python 3.10 or later and uses the standard library. The second uses a C++17 compiler and gzip. The Python verifier accepts only axioms belonging to the claimed order problem and proves the derived lines by reverse unit propagation. The C++ verifier checks the original axiom numbering and uses explicit resolution in the reverse direction, followed by weakening. Its argument 135 selects the strict comparison condition in the paper. The 120 mode is for an earlier experiment and should not be used on this certificate.

- SHA-256 of the certificate is `c676f6cb0d1750c78fbe3b9043c5dfa98530a106c551f3ab6e141df6c92d9299`.
- Python reports 105,187 axioms and 98,940 inferences. The independent replay uses 1 unit, 8,204 AP clauses and 96,982 cycle clauses. It performs 10,636,823 resolutions and ends at empty clause 2,117,226.
- The certificate concerns only Lemma 2. The remaining arguments are in the paper.

`make experiments` runs the [finite tests](experiments.py) and compares the output to [checks.txt](checks.txt). These include 126 schedules on the signed interval of radius 192, five invalid proof controls and exact rational checks. The schedules test the block rules with different activation times. They do not prove any asymptotic claim. `make paper` builds the PDF using pdfLaTeX. `make all` runs the checks and builds for the first four manuscripts.

## Optional rediscovery

The scripts under [discovery](discovery/) are unnecessary for verification. The following commands record how the certificate was found. Use an environment with `python-sat==1.9.dev27` and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985) on the path. Run from the repository root in a POSIX shell. Allow several hundred megabytes of temporary space. Solver versions or builds may change the search path or exceed the conflict budget.

```sh
mkdir -p build
cd build
PIVOT=20 EQUAL=0 BAND=270 python3 ../discovery/prove.py 135 5 all cd19 200000 b.drat
drat-trim b.drat.cnf b.drat -L b.lrat -c b.core -U
python3 ../discovery/compact.py b
python3 -O ../verify.py b.rup.gz
```

The generator omits some cycle clauses for speed. Every remaining clause is necessary for an avoiding order in the sense that any such order must satisfy it. Refuting a subset is sufficient. The extractor retains the used sources and positive hints. The direct checker does not rely on the solver, the generator, the extractor or the correctness of their labels.

## Credits and limits

Tony Montero Canete initiated and authorized the project. OpenAI Codex (GPT-6) developed the mathematics, wrote the paper and code, ran the computations and used separate agents for adversarial review. This is a submission for external review. No personal verification by the submitter, human peer review or formal proof of the manuscript is claimed.
