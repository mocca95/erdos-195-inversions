# A single listing with small counts through every anchor

This construction shows why the Fourier obstruction in [the main theorem](frozen.md) needs more than a uniform sublinear bound on counts through individual labels. It is not a counterexample to the original problem.

**Proposition.** There is an enumeration of all the integers with the following simultaneous properties on $B_N=[-N,N]\cap\mathbb Z$ as $N$ tends to infinity through all integers.

* The cut at the first $N$ labels of the restriction has every centered real-frequency exponential sum $o(N)$ uniformly in the frequency.
* The maximum, over all $b\in B_N$, of the number of ordered arithmetic fours in $B_N$ containing $b$ is $o(N)$. This includes both directions and all four positions for the anchor.
* The normalized rank profile is the two-branch profile for the same opposite binary orders at all scales, up to $o(1)$ in normalized mean absolute error. In particular there are $o(N^2)$ ordered arithmetic fours.

Thus even uniform sublinear counts per anchor do not suffice in place of exact avoidance in a proposed constant Fourier obstruction.

## A colouring

Choose positive integers $k_j$ increasing sufficiently fast that $k_{j+1}/k_j\to\infty$ and
$$
                  k_j\log_3 2 \longrightarrow 1/2\pmod1.
$$
This is possible since $\log_3 2$ is irrational and irrational rotations are dense. Choose a strictly increasing sequence $T_j\to\infty$ with $T_{j+1}-T_j\to\infty$ and $\log k_{j+2}=o(T_j)$. Use natural logarithms except where a base is indicated. In $[T_j,T_{j+1}]$ let $\lambda=(t-T_j)/(T_{j+1}-T_j)$ and form the vector of weights with $1-\lambda,\lambda$ at positions $j,j+1$ and zero elsewhere. Denote it by $w(t)$, extended constantly to the left of the first interval. It is continuous, and $\|w(t+s)-w(t)\|_1=o(1)$ uniformly for bounded $s$ as $t\to\infty$.

For $n\ne0$ define
$$
          C(n)=\operatorname{sgn}(n)\operatorname{sgn}\!
             \left(\sum_i w_i(\log|n|)\cos(2\pi k_i\log_3 |n|)\right)
$$
using $+1$ for an inner zero, and set $C(0)=1$. Use $L$ for sign $+1$ and $H$ for sign $-1$.

The following elementary estimates will be used. When $T_j\le\log N<T_{j+1}$ put $K_N=k_{j+1}$ and $M_N=N/K_N^2$. Then
$$
 \sup_{\xi\in\mathbb R}\left|\sum_{n\in B_N} C(n)e(\xi n)\right|=o(N).       \tag{1}
$$
Also for $|d|\le 2N$, simultaneously for all integers $|b|\le M_N$ except for $o(N)$ choices of $d$, one has
$$
 \begin{split}
 C(b+d)&=C(d),\qquad C(b-d)=-C(d),\\
 C(b+2d)&=-C(d),\qquad C(b+3d)=C(d).
 \end{split}                                                     \tag{2}
$$
One may use a single exceptional set of $d$ for all such $b$.

Here are details. On any fixed scaled interval $\eta N\le n\le A N$ with $\eta>0$, the pair of phases
$$
        (k_j\log_3 n,k_{j+1}\log_3 n)\pmod1
$$
is equidistributed on the two-torus in the limit. In fact for each fixed nonzero integer pair $(u,v)$ put $m=u k_j+v k_{j+1}$. Then $|m|\to\infty$, $|m|=N^{o(1)}$, and
$$
            \sup_\xi\left|\sum_{\eta N\le n\le AN} e(m\log_3 n+\xi n)\right|=o(N).
$$
Reduce $\xi$ to $[-1/2,1/2]$. If $|\xi|\ge D|m|/N$ use summation by parts and the bounded variation $O_{\eta,A}(|m|)$ of the logarithmic phase factor, giving $O_{\eta,A}(N/D)$. Otherwise the sum divided by $N$ is, up to $O_{\eta,A,D}(|m|/N)$ and a constant phase, the integral of $e(m\log_3 x+N\xi x)$ on $[\eta,A]$. The phase derivative is monotone and its derivative has magnitude $\gg_{\eta,A}|m|$. The interval on which the phase derivative has magnitude $\le\sqrt{|m|}$ therefore has length $O_{\eta,A}(|m|^{-1/2})$. Integrating by parts on the at most two remaining intervals gives the same bound. Let $D$ tend to infinity after $N$.

Along any subsequence pass to a further one where $\lambda$ at $\log N$ converges. On the fixed scaled interval the weights can be frozen at that limit in the two slots $j,j+1$, even if the interval meets a neighbouring stage, with $o(1)$ uniform error inside the sign. Any limiting convex combination of the two cosines on the two-torus has a null zero set and its sign has mean zero by joint half-translation. Equidistribution therefore shows that a perturbation $o(1)$ changes the signs at only $o(N)$ sites. Approximating this sign in mean by trigonometric polynomials of zero mean, first cutting off near the zero set, gives (1) on the positive interval by the displayed exponential estimate. The negative interval follows by reflection. Let $\eta$ tend to zero to cover $B_N$.

For (2), on $\eta N\le |d|\le 2N$ all weights at the relevant sites may again be frozen at $\log N$. Shifting any such site by at most $M_N$ changes the two frozen phases by $O_\eta(K_N M_N/N)=o(1)$. Multiplication by three changes them by integers, multiplication by two by $1/2+o(1)$ modulo one, and reflection negates the outside sign. The same null-zero-set argument and then $\eta\downarrow0$ give (2).

## A well-order

Let $u(n)=\sum_{i\ge0}e_i(n)2^{-i-1}$, where $e_i(n)$ is the $i$th binary bit of the signed integer interpreted modulo $2^{i+1}$. Compare integer labels by the increasing value
$$
       g(n)+R(n),\qquad
       g(n)=\log\log(e^2+|n|),\qquad
       R(n)=\begin{cases}
           u(n)/2 & C(n)=1,\\
           1-u(n)/2 & C(n)=-1.
       \end{cases}                                             \tag{3}
$$
Break ties by absolute value and then signed value. Every bounded sublevel set is finite since $g(n)\to\infty$, so this is a listing.

On $M_N\le |n|\le N$ the oscillation of $g$ is $o(1)$ since $\log K_N=o(\log N)$. The number of excluded labels is $o(N)$. Uniformity (1) restricted to each fixed residue class by finite Fourier expansion implies the empirical law of $R$ is uniform in the limit. Indeed at each fixed bit depth the dyadic interval of $u$ is determined by the residue, and each sign fills asymptotically half of every residue. Values at dyadic endpoints are harmless by going to finer depth. Convergence of the cumulative distributions is uniform by continuity of the limiting law. Therefore the normalized ranks in (3) differ from $R$ by $o(1)$ on the retained labels. In particular the first $N$ labels of $B_N$ agree up to $o(N)$ changes with $L\cap B_N$, proving the Fourier and rank assertions.

## Uniform anchor bound

Fix $b\in B_N$ and its position in a proposed ordered arithmetic four. For each of the other three sites, the number of steps placing it in $(-M_N,M_N)$ is $o(N)$ uniformly, by injectivity. Discard these steps.

If $|b|\le M_N$, use (2), reversing the description of the progression if necessary so the anchor is first or second. For an endpoint the remaining three colours are alternately $+,-,+$ or $-,+,-$. For a middle position the colours of $b-d,b+d,b+2d$ are also alternating. For the other three sites a colour comparison in (3) agrees with $L$ before $H$ except when one of the moving values $u(n)$ lies arbitrarily close to one. Uniformly in $b$ the latter steps for any fixed neighbourhood of one of length $2^{-h}$ number $O(2^{-h}N+1)$ per site, since the first $h$ bits are forced apart from a possible dyadic endpoint. More precisely $u(n)>1-2^{-h}$ forces all those bits to be one. Let $h$ tend to infinity after $N$. Thus the remaining three labels cannot be monotone apart from $o(N)$ steps.

If $|b|\ge M_N$, all four sites have the same drift up to $o(1)$. First consider the ideal order with all $L$ labels first in increasing lexicographic order on bits read from the least significant, then $H$ labels in the reverse order. This resolves any dyadic ambiguity, for example $u(1)=u(-2)=1/2$. At the least significant bit where the step is nonzero, the bits alternate. A three-term run in either block cannot be ordered. For a split into two consecutive pairs, the first pair and the last pair have the same orientation in the binary tree, so opposite orientations in the two blocks. Thus the ideal order avoids four.

For any fixed $h$, steps divisible by $2^h$ cost $O(2^{-h}N+1)$. In the remainder the first $h$ bits distinguish each adjacent pair. If both sites have the same colour, the binary prediction of this comparison can fail under (3) only if the moving site of the pair has $u$ within $o(1)$ of a depth-$h$ dyadic boundary. This includes possible ties of binary values. If the colours differ, failure similarly requires $u$ within $o(1)$ of one. Each adjacent pair has a moving site. For each fixed boundary the proportion of labels in $B_N$ whose $u$ is in such a shrinking interval tends to zero by the binary uniform distribution of all labels. Injectivity in the step therefore costs $o_h(N)$ choices uniformly in $b$. For all remaining steps the adjacent comparisons agree with the ideal order. Letting $h$ increase proves the second assertion of the proposition.

## What the construction misses

The construction actually has infinitely many ordered fours at one of the three fixed anchors $3,-1,-5$. Even more, if $A(N)$ counts all ordered fours in $B_N$ starting at one of these anchors with odd step, then
$$
                         \sum_j A(3^j)/3^j=\infty .
$$
Indeed use $r_0=0$, $r_1=2$ modulo eight and $b=3$ in the triadic propagation of [triadic.md](triadic.md). On both classes $u(n)\le3/8$, whereas for odd $n$ one has $u(n)\ge1/2$. Consequently for a sufficiently small fixed $\epsilon>0$ the two selected classes of colour $L$ precede all odd labels, which precede the two classes of colour $H$, throughout $N^{1-\epsilon}\le |n|\le N$. This follows from the gap $1/16$ in $R$ since the drift oscillation there tends to $-\log(1-\epsilon)$. Hence the downward transitions of the interpolated colours in the cited proof have measure at most
$$
                     O(N^{-\epsilon})+O(A(3N)/N).
$$
Here the colours are already global, and $b_i=3-4i$ with $0\le i\le2$ are precisely the three anchors, each with a finite past. A summable right hand side would force convergence to an indicator, contradicting (1) on intervals in a fixed residue class. Thus the series diverges. In particular at least one of the anchors has infinitely many such fours, despite the uniform $o(N)$ bound in the proposition.


## Why the type of the order matters

The ideal order used in the proof is a total order on the integers with no ordered four. The colour satisfies $C(-n)=-C(n)$ for $n>0$, so $L$ has exactly $N+1$ labels in $B_N$. By (1) this cut is Fourier-uniform, even though no cut of this kind can remain Fourier-uniform in an avoiding listing by [the main proof](frozen.md). Every label of $H$ has infinitely many predecessors in the ideal order.
