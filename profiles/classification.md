# The structure at one Fourier-uniform cut

We use Sections 3 and 4 of [Two possible ranks from linear phases](../output/pdf/choices.pdf) for simultaneous decomposition and the estimate on the third largest horizontal mass. The other inputs are [Green and Tao, Theorem 1.11](https://arxiv.org/pdf/1002.2028#page=10), [Tao, Corollary 1.2](https://arxiv.org/pdf/1711.04337#page=2) and the elementary parity separation argument in [Long triples around a balanced centre, Section 3](../output/pdf/centre.pdf).

## Claim

Take any sequence of orders on intervals of $N$ consecutive integers with $o(N^2)$ ordered arithmetic fours (both directions). A cut partitions the order into an initial part $L$ and final part $H$. Write $a=|L|/N$, and assume for some fixed $0<c<1/2$ that $c\le a\le1-c$ and
$$
 \sup_{\xi\in\mathbb R}\left|\sum_{n\in I}(1_L(n)-a)e(\xi n)\right|=o(N). \tag{1}
$$
Pass to a subsequence. There is a binary order on the signed integer residues so that, at each fixed depth, deleting $o(N)$ labels makes $L$ follow that order and $H$ its reverse. A binary order picks one preferred child at each node of the binary residue tree, splitting each class modulo $2^h$ into its two children modulo $2^{h+1}$. Within a leaf there is no prescription.

More explicitly, let $u_m(x)$ be the zero-based index of $x$'s class at depth $m$, divided by $2^m$. Let $u(x)=\lim_m u_m(x)$. For the original position $p(x)$, starting at one,
$$
 \frac1N\sum_{x\in I}
 \left|\frac{p(x)}N-
 \begin{cases}
    a u(x), & x\in L,\\
    1-(1-a)u(x), & x\in H
 \end{cases}\right|=o(1).
$$
The subsequence accommodates choices of preferred children. For any one fixed depth the conclusion with a tree allowed to vary holds along the whole sequence by contradiction. This is a structure theorem conditional on (1). We do not obtain (1) from avoidance.

## A positivity bound

If $F_0,\ldots,F_3$ take values in $[0,1]$ on a finite-dimensional torus, each integral is at least $d>0$, and their sum of integrals is at least $1+d$, then
$$
 \int F_0(y_0) F_1(y_1) F_2(y_2)
 F_3(y_0-3y_1+3y_2+t)\,dy_0dy_1dy_2\ge c_d>0
$$
uniformly in $t$ and dimension. Push the two middle functions forward by multiplication by three, and reflect signs as appropriate to turn the integral into a fourfold convolution. Each new function still has the same integral and lies in $[0,1]$. At level $d/8$ their superlevel sets have measures at least $7d/8$ each with sum at least $1+d/2$. For any pairing the sum of the two pair sizes, capping each pair sum at one, is at least $1+d/2$. By [Tao's Corollary 1.2](https://arxiv.org/pdf/1711.04337#page=2), the two popular sums at a sufficiently small fixed threshold $\theta(d)$ have measures summing to at least $1+d/4$. Thus they overlap after reflection and translation in measure at least $d/4$, giving the result. The zero-dimensional torus is immediate.

## Filling both branches on all the labels

We construct two auxiliary linear orders $<_{L},<_{H}$, both on all $N$ labels, with three properties.

1. For each $D=L,H$, the normalized position in $<_{D}$ agrees up to $o(1)$ in mean over $D$ with the normalized position in the actual order restricted to $D$.
2. Only $o(N^2)$ progressions $x_0,x_1,x_2,x_3$ in the interval have $x_0<_{L}x_1<_{L}x_2$, or $x_1<_{H}x_2<_{H}x_3$.
3. Only $o(N^2)$ have $x_0<_{L}x_1$ and $x_2<_{H}x_3$ together.

All steps can have either sign. Here and below a strict order precludes repeated labels.

To prove this, fix $J$ and divide each part in occurrence order into $J$ equal bins up to rounding. Apply the simultaneous decomposition of Section 3 of the rank paper to all $2J$ indicators. Write $P_j$ for the vertical integral at a horizontal coordinate and $P_D$ for the sum within part $D$. Denote label $n$'s horizontal coordinate by $s_n$. We may arrange
$$
 \int |P_L-a| = o(1), \qquad \int (1-\max_{j\subset L}P_j-\max_{j\subset H}P_j)=o(1). \tag{2}
$$
For fixed $J$ these small quantities can be made arbitrarily small. The first estimate follows by the exponential test of (L) in Section 3 of the rank paper applied to the sum of the first $J$ indicators with mean $a$, using (1) here. The second follows from the third-largest-mass result of Section 4 of the rank paper. Outside small exceptional sets, both part masses are bounded below by $c/2$, and the discarded bins have arbitrarily small total mass, so the two largest bins must be one from each part. In this application each branch's boundaries can depend on $N$. The cited proof uses consecutiveness of the groups and does not require the sizes to be equal.

For each part form the Lipschitz probability weights
$$
 W_j=\frac{P_j}{\max(c/2,P_D)}
       +1_{j=\text{first in }D}\left(1-\frac{P_D}{\max(c/2,P_D)}\right).
$$
For each label choose the maximizing bin in each part and order first by this bin then by the numerical label. Ties for the maximum can be broken arbitrarily. Below, equidistribution for bounded-complexity Lipschitz functions is used only for the weights, never for that discontinuous choice.

Indeed $\int(1-\max_{j\subset D} W_j)=o(1)$ by (2). The same holds for the average over the labels by one-form equidistribution. Thus in mean the vector of weights on labels differs by $o(1)$ in $\ell^1$ from the chosen vectors of zeros and ones. The selected proportion per bin is $1/J+o(1)$, since $P_j$ integrates to $|D|/(NJ)+o(1)$ and the denominator is $|D|/N+o(1)$ in mean. Also the selected bin agrees with the actual one for all but $o(N)$ labels in its part. To see the last assertion, test each original indicator $f_j$ against $W_j(s_n)$. Replacing by the structured component, one-form equidistribution gives $\int P_j W_j$ up to an arbitrarily small error. The small error term costs its $L^1$ norm and the uniform error is negligible by the exponential approximation argument of Section 3 of the rank paper. Summing this integral over both parts and all bins gives $1-o(1)$ by (2).

Now fix any four bins, in increasing order and with part pattern $LLLH,LHHH$ or $LLHH$. The unweighted four-form counting conclusion of Green and Tao (GT Theorem 1.11 with the flag condition as in the rank paper) gives an integral over horizontal progressions, followed by a vertical integral of the type in the positivity bound, with possibly a varying shift $t$. This description follows from the degree-two progression subgroup by lifting each horizontal progression with a group progression. Changing to other lifts merely translates the vertical coordinates. The real variable follows the four-term progression in $[0,1]$, the residue and first torus coordinate follow Haar progressions. The normalization is $N^{-2}$ times the sum over start and step, so the marginal of each horizontal site is bounded by an absolute multiple of the reference probability measure. The usual partition into short real intervals and residue classes handles the virtual coordinates, exactly as in Section 3 of the rank paper with no step cutoff. Replacing the actual bin indicators by the structured ones costs an arbitrarily small error by generalized von Neumann and $L^1$ control.

The actual bin count is $o(N^2)$. In the horizontal integral, except on a set of arbitrarily small measure, each weight for the designated bin is either close to zero or close to one. If all four are close to one, the four masses differ arbitrarily little from their corresponding $a,1-a$. Their sums in the three cases are $1+2a,3-2a,2$, respectively. The positivity bound therefore gives a fixed positive lower bound on that set. It follows that the integral of the product of those four weights is arbitrarily small. Applying the same four-form equidistribution directly to those Lipschitz weights and then replacing them on labels by the maximizing-bin indicators gives $o(N^2)$ such configurations of chosen bins, in the same fixed-$J$ sense. All these uses require only complexity bounds set before the growth function is fixed at the trial complexity, as in Sections 3 and 4 of the rank paper.

Ties of bins in one part for any two sites contribute $O(N^2/J)+o(N^2)$ progressions by the bin counts and injectivity of any two-site projection. Thus for fixed $J$ the errors in properties 1–3 are bounded by $O(1/J)$ after normalization, plus errors made arbitrarily small depending on $J$. Taking a diagonal sequence with $J$ increasing proves all three properties at once.

## Propagation from inner intervals

In any fixed relative interval $D$ whose length is less than its distance to both ends of the ambient interval, each auxiliary order has only $o(N^2)$ ordered triples inside $D$. Each triple extends at both ends in the ambient interval, so this follows from property 2, using the extension after the triple for $L$ and before it for $H$.

Take a smaller interval $K$ with fixed positive relative length and a sufficiently large concentric enlargement inside $D$, for instance triple its length. Apply the separation argument of Section 3 of centre.tex to each auxiliary order. It shows that, after deleting $o(N)$ labels of $K$, the even and odd labels of $K$ separate. One may take the ambient interval exactly triple the length of $K$, centered on it up to rounding. Both parities have size asymptotic to one sixth the ambient length, larger than the one-twentieth required there, and both reflections of each pair stay inside that ambient interval. Rounding off $O(1)$ boundary labels does not matter. The same applies inside each fixed residue class in progression coordinates. Hence the two auxiliary orders are binary up to any fixed depth on $K$, with $o(N)$ deletions.

Cover any compact interior subinterval by a finite chain of such $K$'s with overlaps of positive relative length. At fixed depth the trees for a given part agree on overlaps because each leaf has a positive proportion of labels there. Moreover if $X$ denotes the normalized auxiliary rank in the entire interval, its empirical distribution on an overlap and on either of the two windows differ by at most $O(2^{-m})+o(1)$ in cumulative distribution at depth $m$. In each window, for any threshold on $X$, all but at most one leaf are wholly above or below the threshold after the deletions. The overlap has all leaves in equal proportions, up to $o(1)$. This proves the bound uniformly in the threshold.

Extract the subsequence fixing all the trees, for a countable nested exhaustion by compact interior intervals and their finite covers, at all depths. Any two windows can be connected by a finite chain. Letting $m$ grow shows that all these auxiliary rank distributions agree asymptotically. More explicitly take windows and adjacent overlaps covering an interior interval up to an arbitrarily small boundary proportion, with no triple overlaps. Inclusion-exclusion and the bound above show the common limiting distribution is uniform, since the rank in the entire interval is uniform. Covers can be chosen in this form by taking equal short intervals at a mesh between half and all of their length, and linked at different stages by a common interior overlap. This also follows by comparing the distributions on any fixed positive-length subinterval of a window with that on the whole window.

It follows that the normalized position of a typical label in either auxiliary order is within $2^{-m}+o(1)$ of its leaf's normalized index at depth $m$, up to vanishing errors in mean as $m$ tends to infinity. Indeed a window has approximately equal populations of the leaves, so this is true for its internal ranks, which differ by $o(1)$ from the whole ranks by the uniform cumulative distribution. The omitted boundary can be made arbitrarily small. A label whose limiting binary value lies extremely near a fixed leaf boundary belongs to a set of arbitrarily small relative size, by uniformity of residues to greater fixed depths. Thus at any fixed depth the deletion form of the conclusion follows too.

The two trees must have opposite choices at every node. If the choices agree, take a positive proportion of all four-term progressions starting in its preferred child with step in $2^h(2\mathbb Z+1)$, for a node at depth $h$. The sites alternate between its children. Outside $o(N^2)$ progressions hitting deleted labels, property 3 is violated. This proves opposition. Finally property 1 transfers the normalized rank formula to the true labels, and the same boundary argument transfers the deletion statement. This completes the claim.
