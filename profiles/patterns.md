# Sixteen patterns forced by a cut

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Order the labels $1,\ldots,N$ and let $p(n)$ be the position of label $n$. On an arithmetic progression $n_i=a+id$, $0\le i\le3$, let $\pi_i$ be the rank of $p(n_i)$ among these four positions, starting at one. Use the sixteen permutations $\pi$ of $1,2,3,4$ other than the rotations of $1234$ and $4321$. For a cut with initial segment indicator $C$, the progression realizes $(\pi,t)$ if its pattern is $\pi$ and $C(n_i)=1$ precisely when $\pi_i\le t$.

**Theorem.** For every $\rho>0$ there are $L,c>0$ such that if $N$ is sufficiently large and fewer than $cN^2$ progressions have pattern $1234$ counting both signs of the nonzero step, then for **each** cut either

* a real trigonometric polynomial $T$ of complexity at most $L$ satisfies $\mathbb E_{n\le N}|C(n)-T(n)|\le\rho$, or
* for every one of the 48 pairs $(\pi,t)$ with $\pi$ as above and $t=1,2,3$, at least $cN^2$ progressions of **positive** step realize $(\pi,t)$.

Complexity bounds both the number of frequencies and the sum of absolute coefficients, as in [the rank paper](../output/pdf/choices.pdf). The theorem concerns a single polynomial approximating the specified cut. The second alternative includes the pattern $1324$ with the two numerically exterior labels first and last, and the two interior ones exchanged.

**Corollary.** For a sequence of orders with only $o(N^2)$ progressions with the numerical endpoints in the first and last positions in either order, the normalized rank admits approximation in mean absolute error to each fixed accuracy by **one** real trigonometric polynomial of bounded complexity. Indeed the hypothesis controls the $1234$ and $1324$ counts. Apply the theorem to the cuts at fractions $j/J$, $0\le j<J$, of the positions, then average the complements. Before approximation this gives $p(n)/N$ up to $1/J$.

## 1. A finite lemma

Take indices $-8$ through $14$ with two strict orders, denoted by $<_L,<_H$. Label four sites of a progression by letters $L,H$, allowing repetitions. Read the resulting order by putting every $L$ before every $H$ and using each order within its own letter. Suppose no four-term subprogression, read in either direction, is in increasing order for any of the assignments $LLLH,LHHH,LLHH$. We show that each of the 48 pairs is realized on some four consecutive indices read forwards, with $L$ assigned precisely to the first $t$ ranks.

A triple that extends at both ends by one more site in the interval cannot be monotone in either order, by $LLLH,LHHH$ and reversal of direction. Hence for $h=1,2$ and $D=L,H$ the signs $s_h^D(i)=1[i<_D i+h]$ satisfy
$$
          s_h^D(i)=1-s_h^D(i+h)=s_h^D(i+2h),\qquad -3\le i\le5.
$$
Here $i-h$ and $i+4h$ are available. Also $LLHH$ on $i,i+h,i+2h,i+3h$ rules out two ones for $s_h^L(i),s_h^H(i)$, and the reverse direction rules out two zeros. Thus the signs are opposite.

For $0\le i\le3$ the comparison of $i$ with $i+3$ in each order follows the parity preference of step one. The two sites $i-3,i+3$ lie on the same side of $i$ in the order, as do $i-1,i+1$, by the triple exclusion. If the two pairs lay on different sides, the comparisons from $i-3$ to $i-1$ and from $i+1$ to $i+3$ would have opposite signs, contrary to step-two periodicity. This is the distance-three argument in [the parity paper](../centre.tex).

Thus on each of the four windows of length four starting at $0,1,2,3$, the order $L$ on the sites is given by the same binary order modulo four and $H$ by its reverse. One parity precedes the other, and each parity has a preferred subclass modulo four.

Fix $\pi,t$ as in the theorem. In each window give the sites the letters specified by the desired ranks.

* For $t=1$ read around the cycle just after the $1$. Of the other three ranks the middle one in this traversal is extreme among those three, since the cycle is not monotone. The other two sites have the same parity. Choose the starting parity of the window to put the middle site at the required extreme in $H$. Changing the start by two modulo four preserves this and switches the order of the other pair. For $t=3$ remove the $4$ and use $L$ in the same argument.
* For $t=2$ with the $L$ sites adjacent in the cycle, read around the cycle from the first of that pair. The two pairs require opposite comparisons, since equal comparisons would give a rotation of $1234$ or $4321$. Choose the starting parity of the window to give the first comparison. The reverse order in $H$ gives the other.
* For $t=2$ and alternating letters, the comparisons of the site pairs $(0,2),(1,3)$ relative to the window in $L$ run through all four pairs of signs. If the first two signs are $(u,v)$, the next pairs are $(v,1-u),(1-u,1-v),(1-v,u)$. Reversing one sign to use $H$ preserves the coverage.

This proves the finite lemma.

## 2. Transfer to actual ranks

We use Sections 3 and 4 of [the rank paper](../choices.tex) and the [positivity bound for four vertical functions](classification.md#a-positivity-bound). Take $0<\delta<1/4$ and $\kappa>0$ fixed. Divide each part $L,H$ of the cut into $J$ bins as equally as possible in position order. Cuts with a part of density below $\rho$ already admit a constant approximation. Use the simultaneous decomposition of the $2J$ bin indicators. Denote the projected masses of the bins at a horizontal point $s$ by $P_b(s)$, and their sum in the early part by $P(s)$. The estimate for the third-largest mass applies to consecutive bins of unequal sizes too, as in [the classification proof](classification.md).

Suppose some specified $(\pi,t)$ has count below $cN^2$. We claim that for $J$ large enough depending on $\delta,\kappa$, and decomposition errors and $c$ small enough after fixing $J$,
$$
                     \mu\{\delta\le P\le1-\delta\}<\kappa .
$$
Otherwise a Lipschitz ramp equal to one on $[\delta,1-\delta]$, vanishing outside $[\delta/2,1-\delta/2]$, and one-form equidistribution give at least $\kappa N/2$ labels with projected mass in the wider interval at their sampled horizontal points $s_n$. Discard at most $\kappa N/4$ labels so that in each part the largest bin mass differs from that part's mass by at most $\delta/100$. Indeed the sum of all but the largest two bin masses can be made smaller than $\delta/100$ off an arbitrarily small set, by the third-largest-mass estimate with $J$ fixed. The same holds on the labels, by applying one-form equidistribution to this continuous Lipschitz sum and using Markov's inequality. On the retained set the two largest bins are necessarily one from each part. Choose these bins at each label.

Partition the values of $P(s_n)$ into intervals of width at most $\delta/100$. This gives a set $D$ of density at least $\alpha(\delta,\kappa)>0$, independent of $J$, where the two chosen masses are within $2\delta/100$ of $a,1-a$ for a common $a\in[\delta/2,1-\delta/2]$. By the [counting form of Szemerédi's theorem, Green and Tao, Theorem 6.1](https://arxiv.org/abs/1002.2028) there are at least $b(\alpha)N^2$ progressions of length 23 and positive step in $D$. Each selected bin is used on at most $4N/(\delta J)$ labels of $D$ since its projected mass there when chosen is at least $\delta/3$ and its global mean is at most $1/J$ up to arbitrarily small error. Injectivity of projection onto any two sites bounds the cost of bin ties in either order among the 23 sites by $O(N^2/(\delta J))$. Fix $J$ so at least $b(\alpha)N^2/2$ progressions remain.

On each of these progressions apply Section 1 to the two strict orders of the selected bins. We get a subprogression realizing either an increasing assignment $LLLH,LHHH,LLHH$ in one of the two directions or our specified $(\pi,t)$ in the positive direction, with the selected bins strictly ordered as required. The four selected masses are at least $\delta/3$ each with sum at least $1+\delta/2$, since the ideal sums are $1+2a,1+2(1-a)$ or $2$. Each subprogression arises with bounded multiplicity, since specifying two of its indices in the 23 sites fixes the longer progression. There are finitely many bin assignments after $J$ is fixed.

For at least one such assignment we therefore have a positive lower bound on its normalized four-site count independent of subsequent error choices. To transfer this count, test with four Lipschitz ramps on the assigned bin masses, zero up to $\delta/4$ and one from $\delta/3$ on, and a ramp on the sum zero up to $1+\delta/4$ and one from $1+\delta/2$ on. The integral of their product on the horizontal progressions with the indicated sign agrees with its normalized count on the labels up to arbitrarily small error by four-form equidistribution. For a specified sign use the corresponding convex half of the progression domain in the structured counting lemma. To check the uniform-error estimate with the step restriction, telescope the four factors. For a uniform factor at site $i$ choose two other sites $j<k$. Divide $[N]$ into $M$ equal intervals up to rounding and sum over ordered distinct intervals containing sites $j,k$ in the required direction. The discarded same-interval cases cost $O(N^2/M)+O(N)$ by two-site injectivity. In each remaining term absorb the two interval indicators into the factors at $j,k$. The unrestricted generalized von Neumann bound from Section 4 of the rank paper uses the $U^3$ norm at $i$, which is unchanged. Choose $M$ large first and the uniformity error small enough to cover the $O(M^2)$ terms. On the support the true vertical integral has a positive lower bound by the positivity lemma, uniformly in the shift. Comparing the structured count with the original count of occurrences of the four bins gives a positive proportion of ordered fours or of the specified pattern across the cut. In the latter case the bins need only be in the requested relative order. Take $c$ below this bound and small enough for all earlier estimates. This contradiction proves the claim. The longer progression argument applies only to the selected labels. No counting lemma for 23 original bin indicators has been used.

Finally one-form comparison with test $P(s_n)$, using $C^2=C$, gives
$$
     \mathbb E |C(n)-P(s_n)|=2\int P(1-P)\,d\mu+o(1)
                                  \le 2\delta+\kappa/2+o(1).
$$
Here errors can be made arbitrarily small for fixed parameters. Choose $\delta,\kappa$ small in terms of $\rho$, then approximate the bounded-complexity horizontal function $P(s_n)$ uniformly by a real trigonometric polynomial as in Section 3 of the rank paper. This proves the theorem.

## 3. Sharpness and a limitation

The sixteen patterns cannot be enlarged in general. In the binary order on integers putting bit zero before bit one at the first differing bit from the right, take any subset in this order followed by its complement in the reverse order. For any four-term progression its sites correspond to the four residues modulo four in progression coordinates, with a binary order on them given by the first two differing bit levels. The cases in Section 1 exclude all eight cyclically monotone patterns when both parts are used. With one part only, the first two ranks have opposite positions in the cycle, also excluding all eight. One can choose the subset using Rudin–Shapiro signs as in the last section of [the rank paper](../choices.tex). For $f=2C-1$ all normalized exponential sums are then $o(1)$, so for every fixed complexity bound $\mathbb E[(C-T)f]=1/2+o(1)$ uniformly in $T$. Thus small approximation error is unavailable at that cut.

In the other direction, order a finite interval recursively by residues modulo three, most significant for the order being the least significant ternary digit. At the first differing ternary digit of a progression the endpoints agree and the middle two sites use the other two digits. The endpoints cannot be simultaneously first and last. This example admits separated regions of ranks as in [the two-weight theorem](separated.md), even inside any fixed residue class modulo three in long windows. It supplies no one-sided listing of the integers.

[The finite check](patterns_checks.py) enumerates all eight binary orders modulo four, four window starts and sixteen assignments, and tests the ternary example. See [the output](patterns_checks.txt).
