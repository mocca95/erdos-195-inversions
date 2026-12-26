# Erdős problem 195

## Long steps beyond a finite cut

**Tony Montero Canete · 26 December 2026 · Partial result**

[New manuscript](output/pdf/cuts.pdf) · [LaTeX](cuts.tex) · [Tests](cut_tests.py) · [Recorded output](cut_checks.txt) · [Research log in Spanish](RESEARCH.md)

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

`make experiments` runs the [finite tests](experiments.py) and compares the output to [checks.txt](checks.txt). These include 126 schedules on the signed interval of radius 192, five invalid proof controls and exact rational checks. The schedules test the block rules with different activation times. They do not prove any asymptotic claim. `make paper` builds the PDF using pdfLaTeX. `make all` runs both proofs, the experiments and the build.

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
