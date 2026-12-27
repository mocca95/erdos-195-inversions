# Almost every numerical centre has many long triples on its own ray

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

A triple centred at $b$ means three distinct labels $x,b,2b-x$ occurring in that order. We count steps of both signs together.

**Theorem.** For every $0<\delta<1$ there are $\rho>0$ and $R_0$ with the following property. Take **any** order on $[2N]=\{1,\ldots,2N\}$. For any $R_0\le R\le N$, among $b\in[N]$ following every label of $[R]$, fewer than $\delta N$ fail to have at least $\rho R$ triples centred at $b$ with
$$
                              |b-x|\ge\rho N .
$$
No hypothesis on fours is needed for this assertion.

Consequently, for any fixed listing of the positive integers and any fixed number $B$ of triples, all but at most $\delta N$ labels $b\in[N]$ have at least $B$ such triples for all sufficiently large $N$, with step lower bound depending on $\delta$ but **independent of $B$ and of the listing**. Indeed use the theorem with $\delta/2$, and then fix $R$ large enough. Only a fixed number of entries fail to follow $[R]$. Both endpoints are positive and smaller than $2b$. The conclusion applies in the coordinates of every fixed affine ray in a listing of all integers.

For [problem 195](https://erdosproblemaday.com/problem/195), every such triple in a hypothetical avoiding listing forces
$$
                        3b-2x\ \prec\ 2b-x .
$$
These are many different comparisons at almost every numerical centre. We have not proved they are mutually incompatible.

For comparison, [Ledesma Márquez, MirrorBanach](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/MirrorBanach.lean) treats the frequency of centres in **visit time**, even with simultaneous step residue conditions, under four-avoidance. [MirrorPacking](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/MirrorPacking.lean) gives unconditional packing in time windows. Here we insist on centres in a given **numerical** interval, steps comparable with that interval and endpoints on the same ray. The [earlier balanced-centre result](../centre.tex) gives a quadratic total count at selected radii under avoidance, allowing both rays.

## 1. Dense sets of deficient centres

If the theorem fails we have a sequence with $\rho\to0$, $R\to\infty$ and at least $\delta N$ deficient centres following $[R]$. Any subset of these centres contains at most $3\rho N^2+2N$ fours. Indeed the first three sites of a four determine the fourth. At each middle site there are fewer than $\rho R$ long triples and at most $2\rho N+2$ short ones. Here a four has nonzero step of either sign and occurs in order.

Use the [alternating sums theorem, including Section 5](sums.md) with density $\delta/10$ and target bound $K=1$, obtaining $H$. Choose a fixed
$$
                0<\lambda<\delta/(1000(H+1)),\qquad \ell=\lfloor\lambda N\rfloor.
$$
After discarding centres below $\delta N/3$ and an end piece of fewer than $\ell$ labels, some interval $I=\{a+1,\ldots,a+\ell\}$, $a\ge\delta N/4$, has at least $\delta\ell/2$ deficient centres, by partition into such intervals. Divide them into three consecutive parts in occurrence order, as equal in size as possible. Denote the parts by $F,E,Y$ in that order. Each has at least $\delta\ell/10$ sites for large $N$. The bound for fours is $o(\ell^2)$, so we can use the sums theorem on $F$ and $E$ translated to $[\ell]$, with any fixed target bound. Alternating sums of even length are translation invariant.

## 2. Two lists of reflecting centres

A reflection at $b$ sends $x$ to $2b-x$. After any even number of reflections, the new value is the original value plus twice the corresponding alternating sum.

First apply the theorem to $F$ with target $N$ and $K=2/\lambda$. With its new constant $H'$ this gives a list of $2m$ labels with $2\le m\le H'$ and alternating sum $S_F$ within $H'$ of $N$. We can arrange the following uniform separation, with a fixed $\gamma>0$. Keep **any** subset of its successive pairs $(a_1,a_2),(a_3,a_4),\ldots$ in order. Starting at zero, at each retained reflection the distance to the centre is at least $\gamma N$.

To check this, Section 5 gives at least $\ell^{2m-1}/H'$ lists with the same $S_F$. For any nonempty choice of pairs, the distance test before any retained reflection uses a linear form in the labels independent of the full alternating sum. If any labels are omitted they have coefficient zero in that form, and if all are kept use Section 5. Thus for each test the number of failures is at most $(2\gamma N+1)\ell^{2m-2}$ by fixing all but two labels. There are at most $2H'2^{H'}$ tests. A small fixed $\gamma$ therefore works.

Choose a fixed small $\eta>0$ with
$$
             \eta<\min(1/10,\gamma/10,\lambda/(20H)).
$$
Partition $I$ into consecutive intervals of at most $\lfloor\eta R\rfloor$ sites. One of them contains at least $\kappa R$ targets from $Y$ for some $\kappa>0$ independent of $N,R$. Indeed the number of intervals is at most $1+2\ell/(\eta R)$ and $\ell\ge\lambda N/2$. Let $y$ be the smallest of the selected targets in numerical order.

Discard the pairs of $F$ with negative increment. The remaining increments sum to at least $N-H'$. Keep them just until **before** the next increment would make their sum exceed
$$
                           T=\lfloor y/2\rfloor-H-1 .
$$
For large $N$ this crossing exists and $T>0$. Write $P$ for the sum kept. Each increment is at most $\ell$, so $0\le T-P\le\ell$.

Use $E$ for the correction, with target $T-P$ and $K=1$. Obtain a list of at most $2H$ centres with alternating sum $Q$ within $H$ of $T-P$. In this list we may require every distance to the centre when starting at $2P$ to be at least $\gamma' N$ for a fixed $\gamma'>0$ depending only on $\lambda,H$. Indeed the counting argument of Section 5 applies without change to any fixed starting value since it just adds a constant to the linear forms. We may require $\gamma'=\lambda/(20H^2)$ by using at most $2H$ tests and $\ell\ge\lambda N/2$. Choose $\eta$ above also less than $\gamma'/10$.

## 3. Simultaneous paths

For each selected target $z$ start at
$$
                        x(z)=z-2(P+Q).
$$
These are distinct positive integers, between 2 and $\eta R+4H+3$ by the choice of $T$. In particular they belong to $[R]$ eventually. Run the kept pairs of $F$ and then the list of $E$. The final point is $z$. Changing a starting value shifts each subsequent position by that amount up to sign. Thus every distance to the current centre is at least $\min(\gamma,\gamma')N/2$ eventually, by the separation tests.

All positions stay positive. In the first part the even positions increase from $x(z)$ to $x(z)+2P\le z+2H$, and the odd positions are at least $a-\ell-2H$. In the second part the initial distance from $a$ is at most $3\ell+2H$ since $|Q|\le\ell+H$. Each reflection about a point in $I$ increases that distance by at most $2\ell$, giving positivity by the choice of $\lambda$. Every reflected value is also at most $2N$ since the preceding value is positive and the centres at most $N$.

The start precedes all the chosen centres, and the final point follows all of them. At the first reflection whose output follows its centre $b$, its input precedes $b$, since the centres were used in occurrence order. Equality at a reflection is excluded by the distance bound. This gives an ordered long triple at that centre. Different paths failing there give different inputs by injectivity. There are at most $2(H'+H)$ centres, each deficient, so fewer than $2(H'+H)\rho R$ paths are possible for large $N$. This contradicts the choice of at least $\kappa R$ targets.

[Finite checks](sums_checks.py) · [Output](sums_checks.txt). These test discrete identities used in the proof. They give no estimate of the asymptotic constants.


## 4. How large the unconditional bound can be

The dependence on $R$ has the correct order in the general theorem. Concatenate consecutive blocks of positive integers, with rapidly increasing even endpoints. Inside each block compare by the least significant differing bit, zero first. No triple can occur within a block, since the three sites alternate at the least significant bit of the step. If consecutive endpoints are $R,2N$, every centre $R<b\le N$ has **at most $R$ triples** even counting all steps. Both endpoints are at most $2b-1$, so for an ordered triple the first site must belong to $[R]$. It determines the triple. Taking $N/R$ arbitrarily large at each stage also shows why the divergent number of triples for almost all centres need not have a listing-independent rate. Given any function $g(N)\to\infty$ we can ensure $R<g(N)$ along that sequence. These examples are for unrestricted listings.

## 5. Restricting the steps

For any fixed $q\ge1$ the unconditional conclusion survives if we require $q$ to divide the step. One can use the proof above in a single residue containing a positive fraction of the deficient centres, since all fours there have step divisible by $q$. Equivalently for the listing consequence restrict to each of the $q$ rays separately.

Here is a version allowing other step restrictions **under four-avoidance**. Let $S=-S$ be a subset of the residues modulo $q$, and let $\alpha$ be the largest size of a set of residues $A$ with
$$
                          (A-A)\cap S=\varnothing .
$$
For each $\delta>0$ the theorem with the extra requirement $b-x\bmod q\in S$ holds with at most $(\alpha/q+\delta)N$ exceptions among centres following $[R]$, for four-free orders. The constants can now depend on $S,q,\delta$. The proof also works along sequences with $o(N^2)$ fours. For example for $S$ the nonzero residues at most a fraction $1/q+\delta$ need be excepted.

Indeed in a contrary sequence with $\rho\to0$, $R\to\infty$, choose $H$ using density $\delta/(32q)$ and choose $\lambda$ afterwards as in Section 1. In some $I$ as there the deficient centres have density at least $\alpha/q+\delta/2$, by averaging after the same deletions. More than $\alpha$ residue classes each contribute at least $\delta\ell/(4q)$ such centres, since at most $\ell/q+1$ labels belong to each class. Choose two of these classes $r,s$ with $r-s\in S$, allowing $r=s$. Take an early half of the deficient centres in one class followed by a late half in the other, interchanging the classes according to which median comes first. Omit the medians if needed. Split the early group in two to supply $F,E$ and use the late group for $Y$.

Now all the pivots are in class $r$ and the targets in class $s$ after the possible interchange. The bounded-error sum is still over the actual labels. Every pair of reflections preserves the current residue modulo $q$, and the final point is in class $s$. Thus the starting point is also in class $s$, and the steps are all $\pm(r-s)$ modulo $q$. The proof applies unchanged. For $S=\{0\}$ the same argument works without the four hypothesis using $r=s$ and the count in Section 1 inside that class. For nonzero residues only, that count on the pivot class would test the wrong steps.

The coefficient $\alpha/q$ is optimal in this finite four-free statement. Choose an extremal $A$ and $R\to\infty$ with $R=o(N)$. First take $[R]$ together with all labels of $[2N]$ outside the classes of $A$ in one binary order, then the remaining labels in the reverse binary order. Neither part has a triple. A four across the parts would require two sites in each, with the two pairs making the same comparison at the least significant bit of the step, which the opposite orders preclude. Every $b$ with $R<b\le N$ in a class of $A$ follows $[R]$, and both endpoints of any progression with middle $b$ and step in $S$ are outside the classes of $A$, hence earlier. There are $(\alpha/q+o(1))N$ such deficient centres. This is a finite example and makes no assertion of a four-free listing of all integers.
