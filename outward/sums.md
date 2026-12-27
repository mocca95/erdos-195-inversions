# Alternating sums in the order of occurrence

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Let $E\subseteq [N]=\{1,\ldots,N\}$ be given a total order $\prec$. A four is an arithmetic progression in occurrence order with nonzero step of either sign. An alternating sum uses distinct terms in occurrence order and has the form
$$
                      -a_1+a_2-\cdots-a_{2m-1}+a_{2m}.
$$

**Theorem.** For every $\delta>0$ and $K>0$ there is an integer $H$ such that if $|E|\ge\delta N$ and the order is four-free, every integer $T$ in $[-KN,KN]$ differs by at most $H$ from an alternating sum with $2\le m\le H$. This holds for sufficiently large $N$ depending only on $\delta,K$. It still holds if one permits at most $N^2/H$ fours, on increasing $H$ if necessary.

Two reflections about successive pivots add twice their difference. Thus a bounded supply of starting labels and an ordered dense set of pivots can reach a whole long interval. The [application to centres and residue classes](pivots.md) uses exactly the order condition in this sum. The theorem is not a solution of problem 195.

## 1. Four outer summands

Suppose there are counterexamples with $N\to\infty$, $o(N^2)$ fours, allowed error and allowed number of pairs both tending to infinity. This is the negation of the strengthened claim by diagonal selection. Split $E$ into five consecutive parts as equal in size as possible. We shall use one label from each of parts 1, 2, 4 and 5, in addition to the alternating sum from the middle part.

Work on the cyclic group of order $M=LN$, where $L$ is a fixed integer exceeding $20(K+5)$. For the four outer parts take the laws of a uniform label multiplied respectively by $-1,1,-1,1$. Let $f$ be $M$ times their convolution, so its average is 1. In the discrete Fourier expansion with normalized coefficients these coefficients are products of the four expectations of characters. Each factor has modulus at most 1, and its sum of squared moduli over frequencies is at most $6L/\delta$ for large $N$, by Parseval. In particular the sum of absolute coefficients of $f$ is at most $6L/\delta$.

Choose $y\in[-2N,2N]$ with $f(y)\ge1$, possible by the support and mean. There are a bounded number $r$ of frequencies $\xi_j$ (in turns, multiples of $1/M$) such that
$$
             \max_{j\le r}\|\xi_j h\|_{\mathbb R/\mathbb Z}<\epsilon
                         \quad\Longrightarrow\quad f(y+h)>1/2           \tag{1}
$$
for a sufficiently small fixed $0<\epsilon<1$. Indeed keep frequencies where the first factor has modulus at least $\delta/(100L)$. The omitted absolute mass is at most $6/100$ by Cauchy–Schwarz on the second and third factors. For the kept terms use $|e^{2\pi i t}-1|\le2\pi\|t\|_{\mathbb R/\mathbb Z}$ and the total mass bound. Pass to a subsequence of constant $r$.

Put $D=T-y$. We need an alternating sum $S$ in the middle part and a bounded integer correction $c$ such that
$$
        |S-D|<N,\qquad
        \max_j\|\xi_j(D-c-S)\|_{\mathbb R/\mathbb Z}<\epsilon .        \tag{2}
$$
Then $T-c-S$ is a sum of the four outer terms modulo $M$ by (1). Its absolute value is at most $3N+|c|$, so this congruence is equality with a sum in $[-2N,2N]$. The middle sum fits between the second and fourth parts, giving the required approximation of $T$.

## 2. A finite list of phases

For uniform $n\in[N]$ consider the data $(n/N,n\xi)$ in $[0,1]\times(\mathbb R/\mathbb Z)^r$. We describe their limit and the limiting targets after a bounded correction. Lift $\xi=\xi_N$ to $[0,1]^r$ and pass to convergence $\xi_N\to\xi_*$. Extract convergence of $N\langle h\cdot\xi_N\rangle$ in the extended reals for every $h\in\mathbb Z^r$, where brackets give the representative in $[-1/2,1/2)$. Write $\Lambda$ for the subgroup with finite limits. The limits are additive on it, hence are $h\cdot\beta$ for some $\beta\in\mathbb R^r$ by extending a linear functional from a basis. Put
$$
 W=\{v\in\mathbb R^r:h\cdot v=0\text{ for all }h\in\Lambda\},
 \qquad G=\{g\in(\mathbb R/\mathbb Z)^r:h\cdot g=0\bmod1
                                      \text{ for all }h\in\Lambda\}.
$$
By Smith normal form for a basis matrix of $\Lambda$, $G$ is a finite union of translates of the image of $W$, its identity component $G^0$, and its annihilator is exactly $\Lambda$. Indeed in integral torus coordinates the conditions become $d_i g_i=0\bmod1$ on a set of coordinates, with the others free.

The limiting law is that of $(t,\beta t+g)$ with $t$ uniform on $[0,1]$ and $g$ independent Haar on $G$. Subtracting $\beta n/N$, any character from $\Lambda$ tends to 1 uniformly. For any other character the geometric sum on each interval is $o(N)$ since its frequency has distance from the integers times $N$ tending to infinity. These tests give the stated law by approximation. In a sufficiently small lifted open box this law is carried by parallel affine planes with direction
$$
                      V=\{(s,\beta s+w):s\in\mathbb R,\ w\in W\}
$$
and is absolutely continuous relative to volume on the planes. The box can be taken small enough to meet just one plane locally, by the integral linear equations.

Since $h\cdot\xi_*$ is integral for $h\in\Lambda$, the component of $\xi_*$ in $G/G^0$ has some finite order $q$. On a basis of $\Lambda$ we have $h\cdot(\xi_N-\xi_*-\beta/N)=o(1/N)$. By finite-dimensional linear algebra
$$
                  \xi_N=\xi_*+\beta/N+v_N+o(1/N),\qquad v_N\in W.
$$
Choose $0\le c<q$ with $c\equiv D\bmod q$. After extraction the data $(D/N,(D-c)\xi_N)$ have a limit $(t_*,\beta t_*+g_*)$ with $g_*\in G^0$, since $(D-c)\xi_*$ and $(D-c)v_N$ both belong to $G^0$ modulo one. Choose a lift $w_*\in W$ of $g_*$. Our target is the fixed vector $v_*=(t_*,\beta t_*+w_*)\in V$.

## 3. Every projection has unbounded variation

For labels in the middle part add their occurrence ranks in that part divided by its size, the **time** coordinate. Extract a joint weak limit. Its spatial and phase marginal is dominated by $6/\delta$ times the law in Section 2, and time is uniform. Choose a small open box in lifted spatial and phase coordinates meeting just one plane, of positive limiting mass, with null boundary and diameter less than
$$
                  \min(1/10,\epsilon/(10(r+1))).
$$
Such boxes cover the law up to null sets. The torus coordinates use local real lifts. Restrict the joint limit to the box, retaining the time coordinate, and normalize. Call the resulting measure $\mu$. It has atomless time marginal. For every unit vector $u\in V$, the projection $u\cdot v$ of its position vector $v$ has an absolutely continuous distribution by the volume bound.

For each such $u$ the sums
$$
                     \sum_{i=1}^{k-1}|u\cdot(v_{i+1}-v_i)|          \tag{3}
$$
are unbounded over finite lists of support points $(t_i,v_i)$ of $\mu$ with strictly increasing times.

Here is a proof. Suppose the sums were bounded. At almost every time for the time marginal there is a unique projected value in the support fibre. Indeed if $k$ distinct times have fibres of projected diameter greater than $\eta$, read them in order. At each subsequent time choose one of two values separated by more than $\eta$ at distance greater than $\eta/2$ from the previous choice. Thus (3) exceeds $(k-1)\eta/2$ for $k\ge2$. Only finitely many times can have that diameter for each $\eta>0$. The exceptional times are therefore countable.

The resulting scalar function on the remaining times has bounded variation by (3). Extend it over the interval with the same property by one-sided limits and constant extension over gaps, keeping the assigned values. Reparametrize time by its continuous distribution function to make it uniform on $[0,1]$, or equivalently compose the extension with the nondecreasing quantile map of the time marginal. This gives a function $F$ of bounded variation on $[0,1]$ with absolutely continuous value distribution and representing the projected values almost surely. The reparametrization preserves strict ordering of distinct transformed times.

We give details of the monotonicity needed here. A function of bounded variation is differentiable almost everywhere. Its set of points of derivative zero has image of measure zero. Indeed use arbitrarily small intervals centred at those points with oscillation on the fivefold enlargement at most $5\gamma$ times the original length. Disjoint intervals in $[0,1]$ with fivefold enlargements covering the interior points then bound the outer measure of the image by $5\gamma$. Let $\gamma$ tend to zero. Thus by absolute continuity of the distribution, the derivative is nonzero almost everywhere. On a positive-measure set the derivative has one sign and all secant slopes from each point at distances below a common positive threshold have that sign and absolute value bounded below by a common positive constant. This follows by countable subdivision of the differentiability condition. The local bounds are measurable, since it suffices to test rational neighbours and the countably many discontinuities of the function. Restrict to a smaller interval so that $F$ is strictly monotone on the selected set and then to a compact positive-measure subset on which it is continuous.

Consequently there is a compact set of positive $\mu$-measure on whose points ordering by the transformed time agrees with ordering by the scalar projection, or its reverse, with equal transformed times giving equal projections. Use inner regularity on the full-measure representation and the selected times. For any fixed $\eta>0$ a sufficiently small open neighbourhood of this compact set, inside the lifted box, retains the same order conclusion for pairs with projected values separated by at least $\eta$. This follows by compactness, since the transformed time is continuous in the original time. Its mass among the original labels is bounded below by a positive constant independent of $\eta$, for sufficiently large $N$ depending on $\eta$.

By the counting form of [Szemerédi's theorem](https://arxiv.org/pdf/1002.2028#page=39) this neighbourhood contains $\gg N^2$ four-term arithmetic progressions of labels, with constant independent of $\eta$. Their lifted vectors are arithmetic progressions, since the second differences are integral in every phase coordinate and have absolute value less than one. Only $o_{\eta\downarrow0}(1)N^2$ pairs, in the limiting upper bound, have projections within $\eta$, by weak convergence on the box and the atomless projected law. Each pair belongs to a bounded number of progressions. For $\eta$ sufficiently small, a positive proportion of the progressions therefore occur in order or in reverse, a contradiction. This proves (3).

## 4. A single list and rounding

For each unit $u\in V$ take a finite list with (3) greater than $2\|v_*\|+4$. By continuity and compactness finitely many lists suffice for all directions, with strict slack. We can perturb the chosen points within the support by arbitrarily small amounts to make all times distinct, since the time marginal is atomless. Combine all lists in time order. Refinement cannot decrease (3) in any direction by the triangle inequality.

Write $d_i=v_{i+1}-v_i\in V$ for successive differences. The compact convex set
$$
                       \left\{\sum_i \alpha_i d_i:0\le\alpha_i\le1\right\}
$$
contains $v_*$. Indeed its support in direction $u$ equals half of (3) plus $u\cdot(v_k-v_1)/2$, hence exceeds $\|v_*\|$ for every unit vector in $V$. In a representation of $v_*$ choose an extreme point of the feasible coefficient polytope. At most $\dim V$ coefficients are strictly between 0 and 1, since otherwise a dependence permits perturbation in both directions. Rounding these coefficients to zero gives a subset sum within $\epsilon/10$ of $v_*$.

Each run of consecutive selected differences telescopes to a single ordered pair. For sufficiently large $N$ approximate this fixed finite list by actual middle labels, using small disjoint time neighbourhoods of its support points. The resulting integer alternating sum $S$ has $S/N$ near the first coordinate of $v_*$ and $S\xi_N$ modulo one near the remaining coordinates, with the rounding error just proved and arbitrarily small additional error. The empty selection is allowed in this middle part. Thus (2) holds. The total number of pairs is bounded on the extracted subsequence, as is $c$, a contradiction.


## 5. Multiplicity and long steps

We can require, with a larger $H$ if needed, that for a **single** integer $S_0$ within $H$ of $T$, and some fixed $2\le m\le H$ for that target, there are at least
$$
                              N^{2m-1}/H
$$
representations with that sum and length. Moreover for each such representation, putting $x_0=0$ and $x_j=2a_j-x_{j-1}$, we may require
$$
                        |a_j-x_{j-1}|\ge N/H\qquad (1\le j\le 2m).
$$

Indeed run the same contradiction with this stronger assertion failing for $H$ tending to infinity. In Section 4 each actual middle label retained after telescoping can vary independently in a fixed open neighbourhood of positive limiting mass, giving $\gg N$ choices per label. Make the neighbourhoods small enough that (2) holds uniformly for all those choices. With $2m-4$ middle labels chosen, (1) gives $\gg N^3$ choices for the outer four by the normalization of $f$. All have total sum $S_0=T-c$, with the same bounded correction for this $N$. The implicit constants are positive and fixed on the extracted subsequence.

For each $j$ the linear form $a_j-x_{j-1}$ is independent of the total alternating sum as a linear form. For $j<2m$ use the last coordinate. For $j=2m$ the final coefficient is one in both forms but the penultimate coefficients are $-2$ and $-1$. Thus, fixing all but two coordinates and the sum, a bound $|a_j-x_{j-1}|<\gamma N$ allows at most $2\gamma N+1$ choices, by an invertible two-by-two minor and integrality. Taking a sufficiently small fixed $\gamma>0$ leaves a positive fraction of the representations. This contradicts the assumed failure.

[Finite tests](sums_checks.py) · [Output](sums_checks.txt). These illustrate the reflection and counting identities. The estimates in this note are asymptotic and give no practical value of $H$.
