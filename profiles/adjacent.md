# Almost all the weight on one side of a cut

Tony Montero Canete · 27 December 2026 · Erdős problem 195

## The conclusion

In the [weighted density obstruction](box.md), one can replace $1/6<\delta<1/2$ by **every** $0<\delta<1/2$. Consequently for each $\epsilon>0$ the guaranteed fraction $5/6-\epsilon$ can be improved to $1-\epsilon$.

Explicitly, suppose there is a one-sided listing of all integers with no ordered arithmetic fours in either direction. For each $\epsilon>0$ there is an integer $k$ so that for infinitely many $N=3^j$ the following holds for every cut of the induced order on $B_N=[-N,N]\cap\mathbb Z$. There are complex coefficients and real frequencies with
$$
     w(n)=\max\left(0,\operatorname{Re}\sum_{\nu=1}^k b_\nu e^{2\pi i\xi_\nu n}\right),
     \qquad\sum_{\nu=1}^k|b_\nu|\le1,\qquad
     \sum_{n\in B_N}w(n)\ge\frac{2N+1}{k},
$$
such that one of the two parts has at least $(1-\epsilon)\sum_{n\in B_N}w(n)$ of the weight. The choice of weight and side can depend on the cut. The integer $k$ can depend on the listing and on $\epsilon$. Apply the separation argument of the preceding note with any $0<\delta<\min(\epsilon,1/2)$.

We give the required strengthening of the classification step. We retain the notation of [the preceding note](box.md). Under its contradiction hypothesis use any $0<\delta'<\delta$. One can still assign the two auxiliary orders $L,H$ and the two horizontal masses $a_i,1-a_i$ at each label $i$, with $\delta'\le a_i\le1-\delta'$ apart from negligible errors. In particular $a_i=P_L(s_i)$ for the horizontal point $s_i$ of label $i$, shared by all progressions through it. The one-form equidistribution estimate for $(\delta-P_D)_+^2$ transfers the exceptional measure to the sampled labels for $D=L,H$. The test against $(\delta-P_L)_+$, the third-largest-mass estimate, the maximizing bins and the bound on auxiliary bin sizes only require $\delta'>0$.

## Two restrictions on the splits

A split of a four-term progression uses an initial run in $L$ and the rest in $H$. Empty runs are allowed. Call it increasing if both runs are increasing in their respective auxiliary orders. Assign $a_i$ to an $L$ site and $1-a_i$ to an $H$ site. Fix $0<\tau<\delta'/10$.

All but $o(N^2)$ progressions obey both of the following rules.

1. For each increasing split the four assigned masses sum to at most $1+\tau$.
2. There cannot be two increasing splits with consecutive lengths of the first run.

For the first rule repeat the positivity argument of [the classification proof](classification.md) with a Lipschitz cutoff on the **sum** of the four assigned part masses. It is zero up to $1+\tau/2$ and one from $1+\tau$ on. On the horizontal progressions under this cutoff where the four chosen bins have conditional weights within $\rho$ of one, the four bin masses sum to at least $1+\tau/2-4\rho$. Each is at least $\delta'-\rho$ off the exceptional sets. Choose $\rho$ much smaller than $\delta'^3$ and $\tau$. The vertical integral is bounded below by the positivity lemma, uniformly in any shift.

For the second rule fix two such splits and a compatible pair of bin assignments. Require strict increase in each run, the same bin at each unchanged site across the assignments, and two bins from different parts at the changing site. Every pair coming from the maximizing bins has that form once ties are removed. Outside the exceptional sets, on a horizontal progression where all five bin choices have conditional weights within $\rho$ of one, the two selected vertical functions at the changing site sum to a function $S\le1$ of integral at least $1-\rho$. The other three functions each have integral at least $\delta'-\rho$. The **sum** of the two vertical integrals is at least
$$
                         (\delta'-\rho)^3-\rho>0.
$$
Indeed, replacing $S$ by one costs at most $\rho$ because each vertical coordinate is individually Haar and the other factors are bounded by one. The remaining three coordinates are independent Haar. For the degree-two progression fibre this follows from $y_0-3y_1+3y_2-y_3=t$ with Haar law on the coset. Every projection onto three coordinates is onto since multiplication by three on the vertical torus is surjective, and preserves Haar probability. Both counts use the same coset and the same lifts at their horizontal progression. No independence of four coordinates is assumed.

In both arguments each fixed true bin count is zero. By the same counting comparison as in [the previous note](box.md), the horizontal configurations with the indicated near-one weights (and cutoff in the first case) therefore have arbitrarily small measure. Transfer by the product of those four or five Lipschitz weights, with the cutoff in the first case. Two weights at one site are multiplied there before applying the four-form estimate. Weights away from zero and one and part masses below $\delta'$ have arbitrarily small exceptional measure. More explicitly, on the good set each selected auxiliary bin has weight at least $1-\rho$, and the product for any wrong choice is at most $\rho$. For a fixed number of bins one may take $\rho$ arbitrarily small before setting the remaining errors. On labels two different sites in the same run tied in their selected bins cost $O_\delta(N^2/J)$ in total, as before. Let $J$ grow sufficiently slowly on the entire sequence of triadic radii. This proves both rules, with the same two orders and masses at each radius for all the progressions tested. Progressions through exceptional labels are negligible by the one-site marginal bound.

## Six labels suffice

Take six consecutive positions of a nonconstant progression, numbered 1 to 6, for which the two rules hold on every four-term subprogression in both directions. Suppose $2<_{L}3<_{L}4$.

* On 2345 the split $LLLH$ gives $a_5\ge a_2+a_3+a_4-\tau$. By the second rule neither $LLLL$ nor $LLHH$ can be increasing there. Thus $5<_{L}4$ and $5<_{H}4$.
* If $3<_{H}2$, the split $LLHH$ on 5432 gives $a_2+a_3\ge1+a_5+a_4-\tau$, impossible by the first inequality. Therefore $2<_{H}3$.
* If $3<_{H}4$, the split $LHHH$ on 1234 gives $a_2+a_3+a_4\ge2+a_1-\tau$, again impossible. Thus $4<_{H}3$.
* Now $5<_{H}4<_{H}3$, so $LHHH$ on 6543 gives $a_3+a_4+a_5\ge2+a_6-\tau$. But the first inequality gives $a_3+a_4+a_5\le2a_5-a_2+\tau\le2-3\delta'+\tau$, a contradiction.

Reflecting the numerical positions and reversing and exchanging the two orders as in the previous note excludes 234 and 543 in $L$ and 432 and 345 in $H$. The latter exchange complements the masses. Consequently the two auxiliary orders have few interior triples and are binary up to negligible deletions at each fixed depth. They must be opposite. Indeed, if the orders agree at a node, on a positive proportion of alternating six-term progressions both 1234 and 3456 admit increasing $LLHH$. Hence
$$
            a_5+a_6\ge1+a_3+a_4-\tau\ge2+a_1+a_2-2\tau ,
$$
which is impossible. The exceptional progression count for four sites lifts to six sites by bounded multiplicity, exactly as before.

This supplies the entire classification needed in [the transport and first-exit proof](box.md). In those sections the only lower bounds on nonexceptional masses are positivity for the fixed leaves and the lower bounds $\delta^2,2\delta^3$ for the independent tests. Taking $\kappa<\delta^3/1024$ and then choosing the approximation errors as there proves the assertion for every fixed $\delta>0$.

## Finite verification

Two increasing splits, even on different progressions, cannot use opposite letters at two shared labels. Otherwise the two complementary pairs contribute two to the sum of the eight masses, and the remaining four terms add at least $4\delta'$, exceeding $2+2\tau$ by the choice of $\tau$. The [finite check](adjacent_checks.py) enumerates all $720^2$ pairs of total orders and tests this condition together with the exclusion of consecutive splits. Exactly 29,880 pairs pass the two necessary tests. They all satisfy the four triple exclusions used above. Passing does not imply the existence of consistent masses. The check also illustrates the three-coordinate projection on finite cyclic groups where three is invertible. See [the output](adjacent_checks.txt). The proof for tori is analytic and uses surjectivity, without requiring injectivity.

## Limitation

No fixed lower bound for $1/k$ as $\epsilon$ tends to zero is provided. If a part may have zero mass on a set of horizontal coordinates, the argument giving positive mass to the three unchanged sites fails there. Also, the absence of a branch may prevent the construction of auxiliary orders with small bins. The theorem does not decide the original problem.
