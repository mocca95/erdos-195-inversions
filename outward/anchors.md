# A fixed initial ray cannot have a quadratic excess of outward triples when inward triples are sparse

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Fix one four-free listing of the positive integers, so four distinct terms in arithmetic progression with either sign of the step never occur in order. Consider the induced order of $[N]=\{1,\ldots,N\}$ and write $R_N(n)$ for the position of $n$ in that order divided by $N$. An outward triple is an arithmetic progression in occurrence order of positive step, and an inward triple has negative step.

**Theorem.** Along any subsequence $N\to\infty$ on which the number of inward triples is $o(N^2)$, the number of outward triples is also $o(N^2)$. In fact, for each fixed $q=2^m$, every cut in occurrence order differs from a union of whole residue classes modulo $q$ by at most
$$
                          \frac{N}{2q}+o(N)
$$
sites, uniformly over the cuts. The same holds for any fixed affine ray on which the listing is four-free, with the ray parameter as coordinate.

The [window theorem](README.md) locates quadratically many outward triples, but in windows that can change with $N$. The fixed initial segment hypothesis here will be used to put a bounded anchor before a triple.

## 1. The ranks are nondecreasing along almost every dyadic fibre

Reverse the numerical coordinates without changing occurrence order. The [cut lemma](README.md) applies, with its $A$ counting inward triples and $B$ counting outward fours in the original coordinates. Returning to the original coordinates changes terminal intervals to initial ones and permutes the residue classes.

Start with any subsequence as in the theorem. Let $\mathbb Z_2$ denote the inverse limit of the residues modulo $2^m$, with Haar probability measure. Extract weak convergence of
$$
             (n/N,\ n\in\mathbb Z_2,\ R_N(n))
$$
for uniform $n\in[N]$, and denote the limiting variables by $(t,X,R)$. The first two are independent with uniform and Haar laws by counting in each fixed residue class, and $R$ has uniform marginal. For every rational $b\in[0,1]$ and $q=2^m$ approximate the cut $R_N\le b$ by the initial intervals above. Extract simultaneous convergence of their endpoints in scaled coordinates to $\theta_{b,m,r}$, one endpoint per residue $r\bmod q$. All the relevant boundaries have probability zero, so
$$
      \Pr\big(1_{R\le b}\ne 1_{t\le\theta_{b,m,X\bmod q}}\big)\le 1/(2q).
$$
Errors are summable over $m$. For each $b$ the liminf of the approximating bits equals the actual bit almost surely. Taking the infimum of all rational $b$ with liminf one, including 1 by default, represents the rank by a measurable function $R(t,X)$ nondecreasing in $t$ for each $X$.

## 2. Bounded anchors force constancy

Suppose the function is nonconstant up to null sets in $t$ for a positive measure of $X$. Choose a rational $c$ such that a positive measure of fibres have an interior threshold $u\in(0,1)$ for the cut $R\le c$. On each such fibre the interval
$$
                      u/3<s<\min(u/2,1/3)
$$
has positive length and satisfies $R(2s,X)\le c<R(3s,X)$. Thus for a positive measure of $s\in(0,1/3)$ the set $G_s$ of those $X$ satisfying this last condition has positive measure.

For any such $s$, choose a residue cylinder $C$ on which $G_s$ has relative measure greater than $0.99$. This follows by approximating the set in measure by a finite union of cylinders. For $X,Y$ independent uniform on $C$, also $Z=2Y-X$ is uniform there, even conditional on $Y$. By exchangeability the probability of $R(s,X)\le R(s,Y)$ is at least $1/2$. On this event $R(s,X)<R(2s,Y)$ almost surely. Indeed equality would require $R(s,Y)=R(2s,Y)=R(s,X)$. For any fixed value $r$ the set of $Y$ with $R(s,Y)=R(2s,Y)=r$ has measure zero, since otherwise monotonicity on $[s,2s]$ would give a global atom at $r$. Condition on $X$.

Imposing $Y,Z\in G_s$ loses at most $0.02$ in probability. Hence for independent full Haar $X,Y$, $Z=2Y-X$ and independent uniform $s\in(0,1/3)$, the event $R(s,X)<R(2s,Y)\le c<R(3s,Z)$ has positive probability. Choose rational $d<c$ with
$$
     \delta=\Pr\big(R(s,X)\le d<R(2s,Y)\le c<R(3s,Z)\big)>0.          \tag{1}
$$

Fix $q=2^m$. Take independent uniform $a\in[\,\lfloor N/3\rfloor\,]$ and $z\in[q]$. Ignore the negligible event $a\le q$. Test (1) on the three labels
$$
                           a,\quad 2a-z,\quad 3a-2z .
$$
Their scaled positions and residues modulo $q$ tend jointly to the three sites of (1) at depth $m$. Indeed $a\bmod q$ and $2a-z\bmod q$ are asymptotically independent uniform even jointly with $a/N$, and the third residue is twice the second minus the first.

Replace each of the four cut tests by its approximating initial intervals. Each site marginal in the limit has density at most three relative to uniform times Haar. In the discrete sample the bound is $3+o(1)$ relative to uniform on $[N]$, by injectivity in $a$ for each fixed $z$. The total error on each side is at most $6/q+o(1)$. The approximating events converge by the preceding joint law and the null boundaries of the limiting intervals. Thus the liminf of the discrete probability is at least $\delta-12/q$. Choose $q>12/\delta$ before letting $N$ grow.

But the finitely many possible $z$ all precede all sufficiently large $a$ in the fixed listing. Whenever the inequalities hold at such an $a$, the four labels
$$
                       z,\quad a,\quad 2a-z,\quad 3a-2z
$$
form a forbidden four. This contradiction proves $R(t,X)=R(X)$ almost everywhere.

## 3. Consequences

For a fixed rational cut and fixed $q$, within each residue class the limiting rank is independent of the spatial coordinate. Replacing the approximating initial interval there by the better of the empty or full class can only reduce the limiting error, since it is linear in the proposed interval length. Thus the claimed bound holds. Moving cuts follow by extracting a limit of their fractions and approximating that limit by rational values. Since we could start on any subsequence, the error is uniform.

Sample a positive-step three-term progression in $[N]$ uniformly. Its first two ranks tend to independent uniforms, since two independent uniform labels conditioned to form such a first pair sample exactly this pair. The conditioning is on a positive-area spatial region with null boundary, and in the limit each rank is independent of its own spatial coordinate. The same argument applies to the last two ranks. Thus each adjacent comparison is an ascent with probability $1/2+o(1)$. The difference between the probabilities of two ascents and two descents equals the sum of those two individual ascent probabilities minus one, hence tends to zero. Two descents are rare by hypothesis, giving the result for two ascents.

For a sequence of varying four-free orders the same proof works if $R_N(z)\to0$ for every fixed $z$. For fixed $q$ only $o(N)$ choices of $a$ then fail to follow every possible anchor. In a moving window, even one cut of relative size $1/2$ does not itself justify this hypothesis.


## 4. Why moving orders matter

The proof above only needs the exclusion of **positive-step** fours. Without the anchor hypothesis even avoidance of fours of both signs is insufficient.

For $N$ divisible by eight, take the numerical first half before the second half. Within the first half, compare at the least significant differing bit, zero first. Within the second use the opposite rule, one first. No triple can be within a half, since its bits at the first split alternate. An inward triple cannot cross the cut. A crossing four would have to be outward with two sites on each side. Its two pairs have identical bits at their first split, but the two orders demand opposite preferences. Thus there are no fours.

Yet for every even $a\in(N/8,N/6)$ and odd $d\in(N/5,N/4)$ the three sites $a,a+d,a+2d$ occur in this order. The middle cut differs from every union of whole parity classes on $N/2$ labels. Here even a bounded anchor such as 1 has rank bounded away from zero.

[Finite checks](outward_checks.py) verify the residue map and count triples and fours of this example. [Output](outward_checks.txt).
