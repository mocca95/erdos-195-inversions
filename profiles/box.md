# A weighted density obstruction at five sixths

Tony Montero Canete · 27 December 2026 · Erdős problem 195

[Almost all the weight on one side of a cut](adjacent.md) strengthens this result to any fixed positive lower bound on both masses.

## The assertion

Write $B_N=[-N,N]\cap\mathbb Z$, $e(t)=\exp(2\pi i t)$ and $\|h\|_{\rm F}=\sup_{\xi\in\mathbb R}|\,|B_N|^{-1}\sum_{n\in B_N}h(n)e(\xi n)|$. Suppose a listing of all integers of order type $\omega$ contains no arithmetic progression of four distinct terms in occurrence order, with either sign of the step. Write $C$ for the indicator of an arbitrary initial segment of the order restricted to $B_N$, including the two trivial cuts.

**Theorem.** For every $1/6<\delta<1/2$ there is an $\eta>0$ such that at infinitely many radii $N=3^j$, simultaneously for every $C$ and every function $G:B_N\to[\delta,1-\delta]$,
$$
                        \|C-G\|_{\rm F}\ge\eta.                    \tag{1}
$$
The constant can depend on the listing. For cuts whose densities stay in $[\delta,1-\delta]$, allowing $G$ to vary freely with the label strengthens the previous [constant model obstruction](frozen.md). The latter also covers densities closer to the two endpoints.

In particular for each $\epsilon>0$ there is a fixed $k$ so that at infinitely many such radii, for every cut one can choose a weight
$$
            w(n)=\max\left(0,\operatorname{Re}\sum_{\nu=1}^k
                           b_\nu e(\xi_\nu n)\right),\qquad \sum |b_\nu|\le1
$$
of mean at least $1/k$ with at least a $5/6-\epsilon$ fraction of its mass on one side of the cut. For the proof choose $\delta<1/6+\epsilon$. Separate the real compact convex box from the open Fourier-norm ball of radius $\eta$ about $C$. In the mean pairing this gives a real test $T$ of dual norm one with
$$
          \mathbb E[(C-1+\delta)T_+]+\mathbb E[(\delta-C)T_-]\ge\eta,
$$
where $T_+$ and $T_-$ are the positive and negative parts. The dual unit ball is the convex hull of $\operatorname{Re}(b e(\xi n))$, $|b|=1$, by finite-dimensional polarity and compactness. Average $m$ independent samples of these tests with mean $T$. The expected squared error in normalized $L^2$ is at most $1/m$. Choose a realization with $L^1$ error at most $1/\sqrt m$. Taking the appropriate sign and positive part gives weighted excess at least $\eta/2-1/\sqrt m$ over fraction $1-\delta$. Choose $k=m$ large enough to make this at least $1/k$. This proves the consequence.

The proof below uses the [classification argument](classification.md) and [profile argument](frozen.md), detailing the changes for a nonconstant model. Write $L,H$ for the two parts, with bits one and zero respectively. Assume to the contrary that at every sufficiently large triadic scale we have $C_N,G_N$ with discrepancy $o(1)$ as $j\to\infty$. In every fixed residue class on any fixed positive-length interval in scaled coordinates the proportion of ones is between $\delta-o(1)$ and $1-\delta+o(1)$. Test against the residue indicator and approximate the interval in mean by a fixed trigonometric polynomial to any fixed precision.

## A six-label argument

Consider two strict total orders $L,H$ on labels 1 through 6. Mark one of the two letters at each label. For any progression of four labels in either direction and any split into a first run in $L$ and a second run in $H$, including empty runs, impose the following rule. If both runs are increasing in their respective orders, none of the four letters used is marked at its label.

Then $2<_{L}3<_{L}4$ is impossible. Indeed that triple on 2345 with split $LLLH$ marks $H$ at 2,3,4 and $L$ at 5. Thus $5<_{L}4$ by $LLLL$ on 2345. On 5432, $LLHH$ forces $2<_{H}3$ because $L$ at 5 is marked. Applying $LHHH$ on 1234 forces $4<_{H}3$. Applying $LLHH$ on 2345 forces $5<_{H}4$. Now $LHHH$ on 6543 violates the rule at 4. By reversing both orders and interchanging the letters the corresponding triple in $H$ is excluded at the reflected positions. Reversing the numerical progression as well, the exclusions are 234 and 543 in $L$, and 432 and 345 in $H$.

## Obtaining the two trees

Use the simultaneous decomposition in [the finite classification](classification.md), with $J$ bins in each part. In the horizontal coordinates let $P_L,P_H$ denote the two projected masses. For any fixed $\delta'$ strictly between $1/6$ and $\delta$, they are at least $\delta'$ outside a set of arbitrarily small measure. For example test the discrepancy against $(\delta-P_L)_+$ on the horizontal orbit. This bounded Lipschitz function has a uniform exponential approximation of bounded coefficient mass at each fixed trial complexity. Since $G_N\ge\delta$, the one-form equidistribution and small error estimates in Section 3 of [the rank paper](../output/pdf/choices.pdf) bound $\int(\delta-P_L)_+^2$ by an arbitrarily small number. The same holds for $P_H$ using $1-G_N$. All error choices and uses of the growth function are as in that proof. There is no upper bound required on the complexity of $G_N$.

The third-largest-mass result of Section 4 of the rank paper therefore gives one nearly pure choice of bin in each part after conditioning on that part, outside sets of arbitrarily small measure. Here $J$ is fixed first. Use the same Lipschitz weights as in the classification proof, flooring each denominator at $\delta'/2$. On the labels choose an auxiliary ordering for each part by maximizing bin then numerical label. These orders agree in bin with the true part on all but an arbitrarily small fraction of its labels, by the same weighted one-form test. Each auxiliary bin occupies at most $1/(\delta'J)+o(1)$ of all labels by integrating its weight and using the lower bound on the part mass off the exceptional set. Equal bin sizes in the auxiliary orders are unnecessary.

Mark at each label the part with larger horizontal mass there, breaking ties arbitrarily. All but $o(N^2)$ progressions obey the six-label argument's rule on their four sites, after taking a diagonal sequence with $J\to\infty$. Here are details. For each of the finitely many strictly increasing bin assignments within two runs, the count in the true order is zero. In the horizontal count for this assignment, if the selected bins have weights close to one and some assigned part has mass at least $1/2-\tau$, the four bin masses sum to at least
$$
                         1/2+3\delta'-O(\tau)>1
$$
off the small exceptional sets. Each mass is bounded below. The vertical positivity bound in the classification proof therefore excludes these configurations up to arbitrarily small measure. Transfer the estimate back to labels by weighting the horizontal count with the product of the bin weights and a Lipschitz cutoff on the designated part mass, zero up to $1/2-\tau$ and one from $1/2$ on. This weighted count uses the same four-form equidistribution, now for horizontal functions alone. Weights not close to zero or one and part masses below $\delta'$ cost arbitrarily little by their one-point estimates and bounded marginals. Thus violations using distinct bins within each run are negligible. Ties in a run cost $O_\delta(N^2/J)$ by injectivity of any two-site projection and the maximal bin size. Choose $J=J(N)\to\infty$ sufficiently slowly on the whole sequence of successive triadic windows, increasing it as soon as the fixed-accuracy estimates for all larger windows are available. This justifies the diagonal assertion. No six-form equidistribution is used.

Each of the finitely many four-site tests in a length-six progression has bounded multiplicity as its start and step determine that progression. The six-label argument gives $o(N^2)$ ordered triples in both auxiliary orders on any short interior interval whose enlargement by four lengths at each end stays inside the window. Apply the interior propagation proof in [the classification](classification.md) to the auxiliary orders. They are binary at each fixed depth up to $o(N)$ deletions. If both orders prefer the same child at some node, take a positive proportion of length-six progressions alternating between its children starting in the preferred child. In one-based indexing $LLHH$ on 1234 requires site 3 to have $L$ marked, whereas $LLHH$ on 3456 requires $H$ there. This is impossible outside the negligible violations and deletions. Thus the trees are opposite.

To transfer the result, at each fixed depth the leaves are ordered in the auxiliary orders after the deletions. Remove also the labels in any auxiliary bin straddling a boundary between retained leaves. There are boundedly many such bins, each of size $o(N)$ in the diagonal sequence. The remaining labels with correct bins in each true part follow the required leaf order. As in [the overlap argument](triadic.md), the choices stabilize from one triadic window to the next, since each fixed leaf in each part has positive relative mass on the overlap. In particular with preferred parity $P$ and other parity $Q$ the regular labels occur in the order
$$
                         P_L,\ Q_L,\ Q_H,\ P_H .
$$
The bits on $P$ agree on successive overlaps up to $o(N)$ errors by comparison with regular $Q$ labels. The same four-block description holds inside every fixed node.

## Transport at high density

Let $W,X$ be the preferred and other children of $P$ modulo four, and let $W'$ be the preferred child of $X$ modulo eight. Write $N=3^j$ and let $m_j(r)$ be the mean of $C_N$ in class $r\bmod 8$ in $B_N$, for each of the four classes in $P$. For every fixed $b_0$ in the other child of a fixed node and $x$ in its preferred child one has
$$
          C_N(x)\le C_{3N}(3x-2b_0)                               \tag{2}
$$
apart from $o(N)$ choices in $B_N$, when the preferred child is $P$ or $W$. Indeed use consistency of $P$ on the overlap, then the four-block order within the node at radius $3N$ and the progression $b_0,x,2x-b_0,3x-2b_0$. Only finitely many $x$ do not follow $b_0$. Losses at the outer boundary cost $O_{b_0}(1)$ points.

Consider arrows between classes modulo eight. From each class in $W$ there are arrows to both classes in $X$, and from each class in $X$ to both classes in $W$, by varying $b_0$ in $Q$. From each class in $W$ there is also an arrow to the other class in $W$ by taking $b_0\in X$. For each arrow $r\to s$ take three fixed choices $b_0,b_0-4,b_0-8$ producing the required last residue. The images $3x-2b_0+8i$ for $i=0,1,2$ cover the target class in $B_{3N}$ exactly once up to $O(1)$ boundary terms, so
$$
                   m_{j+1}(s)\ge m_j(r)-o(1).
$$
Every class reaches every class in exactly two steps. Consequently for
$$
                  A=\limsup_{j\to\infty}\max_{r\subset P} m_j(r)
$$
there are arbitrarily large $j_0$ at which all four means are $A+o(1)$, by starting two indices after a near maximum. All means on the tail are at most $A+o(1)$. Here and below a residue written as a subset denotes its full class.

Choose $r_0\subset W$, $r_1=W'$ and $0\le b<4$ with $2b\equiv3r_0-r_1\bmod8$. Then $b\in Q$ and $2b\equiv3r_1-r_0\bmod8$ since $r_0-r_1\equiv2\bmod4$. Use the cells of [the preceding profile argument](frozen.md), now on $I=[-1,1]$. Specifically set $F_j(v)=C_{27N}(x)$ for
$$
            (x-b)/N\le v<(x-b+8)/N,\qquad x\equiv r_{j\bmod2}\pmod8.
$$
Always keep the half-open cell convention at every interior grid point. A choice at the single right endpoint $v=1$ costs at most one sample. Write $M_j=\tfrac12\int_I F_j$. Overlap consistency across three steps gives $M_j=m_j(r_{j\bmod2})+o(1)$. The three children of each cell come from $3x-2b+8i$, $i=0,1,2$. By (2) and overlap consistency, the measure of $F_j=1,F_{j+1}=0$ is $o(1)$, even without any near-maximum assumption. In particular $M_{j+1}\ge M_j-o(1)$.

We give precise local estimates for use below. If $j\ge j_0+2$ and $M_{j-2}\ge A-\lambda$, every mean from $j$ through $j+6$ is $A+O(\lambda)+o(1)$ by the arrows. The same holds for $j_0,j_0+1$ without the hypothesis by the choice of $j_0$. All $o(1)$ terms in these estimates tend to zero uniformly on this tail as $j_0\to\infty$. The bounds are for a fixed finite collection of anchors.

For $j\le h\le j+4$, the unequal bits across each arrow from $h$ to $h+1$ occur at most $O(\lambda 3^h)+o(3^h)$ times in (2). Indeed the sum of the three signed differences is bounded by the difference of the means times the target size up to rounding, and the negative contributions are negligible. This works for any of the finitely many anchor choices used below by including its two companions.

At radius $R=3^{h+1}$ this gives
$$
          \#\{z,z+2\in P\cap B_R:C_R(z)\ne C_R(z+2)\}
                       =O(\lambda R)+o(R).                       \tag{3}
$$
For the shift by four first compare the same $x$ with root anchors $b_0,b_0-2$ in $Q$. Vary $b_0$ through three representatives modulo three so the last sites cover $P$ up to bounded boundary errors. Next compare the same $x\in W$ with one anchor in $X$ and one in $Q$. The last sites lie in $W$ and $X$ respectively. Varying the former anchor through three representatives modulo three covers $W$, and the shift by four adjusts the bounded displacement to two. Reverse and translate by four for $X$. This proves (3). The bound transfers to the next smaller window by overlap consistency.

For $k=3,4$ it follows that
$$
 \sum_{n\in P\cap B_{3^kN}}
       |C_{3^kN}(n)-F_j(n/(3^kN))|\ \ll\ \lambda N+o(N).         \tag{4}
$$
Indeed, a label at the larger scale has the form $3^k x+O(1)$ with $x$ the cell representative at $n/(3^kN)$. Apply $k$ successive root arrows to $x$ using any one fixed anchor in $Q$, and correct the final bounded even displacement by (3). Each input or intermediate site represents only boundedly many $n$. Replace the initial bit at scale $N$ by the one at $27N$ by overlap consistency. All implied constants are independent of $\lambda$. This argument covers both larger windows without assuming equality of the model on the two parities.

## Anomalous labels and a fixed exceptional set

For a radius $R$ equal to $27N$ or $81N$ we use two thresholds in the order on $B_R$. Choose $0<\kappa<\delta^3/1024$. Let $U$ be the final leaf in $P$ in the early tree at a fixed depth at least four, so large that $U$ and its preceding leaf together have size below $\kappa|B_R|$ for large $R$. Take the lower threshold at any regular label of the preceding leaf in $L$, and the upper threshold at any regular label of the same leaf in $H$. These labels exist by the residue bounds. Both chosen leaves are in $X$ and outside $W'$. Call a label of $Q$ anomalous if it is outside the open interval between these thresholds, and a label of $W$ or $W'$ anomalous if it is inside the closed interval. All but $o(R)$ of the labels in these classes are nonanomalous by the stabilized order. In particular, regular labels of $U_L,U_H$ are both strictly inside, on opposite sides of all regular $Q$ labels.

For $|x|\le R/8$, let $d$ range over $|d|\le R/8$ in the indicated residue class. All sites whose bits are tested belong to $P$.

* For anomalous $x\in Q$ use $x+d\in U$. One of the patterns $(1,0),(0,1)$ at $x+d,x+3d$ has frequency $o(1)$, since it would give a four with $x+2d\in Q$ between those sites in the order, outside regularity exceptions. Use $(1,0)$ for an early centre and $(0,1)$ for a late one.
* For anomalous $x\in W,W'$ use $d\equiv2\bmod4$, $d\equiv4\bmod8$ respectively. Put $u,v,w$ equal to the bits at $x-d,x+d,x+2d$. The event $u\ne v=w$ has frequency $O(\kappa)+o(1)$. Indeed at most $2\kappa|B_R|+o(R)$ labels of $P$ can be on the wrong side of $x$ for their bit. Outside these errors at the first two sites and regularity errors at all three, $(1,0,0)$ gives a four and $(0,1,1)$ its reversal by preference of the selected child over its sibling in $L$ and the reverse preference in $H$. The step count is at least $R/32-O(1)$, independently of $\kappa$. Hence the bound is at most $256\kappa+o(1)$. For testing this event we use only
$$
             2\,1_{u\ne v=w}=1_{u\ne v}+1_{u\ne w}-1_{v\ne w}.    \tag{5}
$$
All regularity losses here are uniform in the centre by injectivity of each moving site.

Freeze $F=F_{j_0}$. For a real centre $z\in[-1/4,1/4]$ use the same three events with bits $F(z+s t)$ at the indicated slopes $s$ and $t$ uniform on $[-1/8,1/8]$, without a residue restriction. Let $S$ be the set where at least one of the three event probabilities is below $\delta^3$. Then $|S|=o(1)$ as $j_0\to\infty$.

Indeed with $N_0=3^{j_0}$ replace $C_{27N_0}(x)$ on the cells of $F$ by $G_{N_0}(x)$, using $1/2$ at boundary omissions, to obtain $D:I\to[\delta,1-\delta]$. The Fourier transform of $(F-D)1_I$ is uniformly $o(1)$ by consistency on the selected class, the discrepancy assumption on $B_{N_0}$ and integration over equal-length cells. Restricting to a fixed residue costs a bounded exponential expansion. In each of the three tests replace the bits by independent Bernoulli variables of means $D(z+s t)$ for each fixed $z,t$, then average over $t$. The error is $o(1)$ in $L^2(dz)$ by the two-site Fourier estimate in Section 2 of [the profile proof](frozen.md), using (5) for the third event. In that estimate one factor is $F-D$ and the other may be any bounded factor supported in $I$, since only its $L^2$ norm is used. Each of the two specified pairs has probability at least $\delta^2$, and the mixed event has probability at least $2\delta^3$. This proves the assertion.

Fix a small $\lambda>0$. Suppose at an index $j\ge j_0+K$ we have $\|F_j-F\|_{L^1(I)}\le\lambda$ and $M_{j-2}\ge A-\lambda$, with $K\ge3$ fixed and sufficiently large. By (4) the discrete event frequencies at scale $R=27N,81N$ differ from the continuous tests at any $|z-x/R|\le D_0/R$ by
$$
                O_{\delta,\kappa,D_0}(\lambda+N_0/N)+o(1).
$$
Here $D_0$ is a fixed sufficiently large number, for instance $100(|b|+32)$. The replacement of $F_j$ by $F$ in the sum uses their common mesh of width $1/N$ and $N\mid R$. In particular $\sum_{n\in B_R}|F_j(n/R)-F(n/R)|\le R\|F_j-F\|_1+1$ by half-open cells. Moving sites are injective in $d$. Passing from a step residue to the continuous integral and moving the centre cost $O_{\kappa,D_0}(N_0/N)$ by the $O(N_0)$ jumps and the fixed nonzero slopes. Hence every such $z$ for an anomalous $x$ belongs to $S$, taking $\kappa$ small first, then $\lambda$ small, $K$ large and finally $j_0$ large.

## The first change of profile

For $v\in I$ let $x$ be its cell label in $F_j$ and $z_i=3x-2b+8i$ its child label in $F_{j+1}$. Write $b_i=b-4i$, $y_i=2x-b_i$. For a downward change outside the finite past of the anchors, at least one of $x$ at radius $27N$ or $81N$, or $y_i,z_i$ at $81N$, must be anomalous. Otherwise $x$ has the same bit at the two scales by comparison to a common nonanomalous $Q$ label, and the thresholds give $b_i\prec x\prec y_i\prec z_i$. All centres are within the required eighth of their windows for large $j_0$. Their scaled coordinates are within $D_0/R$ of $v/27,v/81,2v/81,v/27$, respectively. Thus for **all** the indices satisfying the conditions of the preceding paragraph, all downward changes lie in
$$
             27S\ \cup\ 81S\ \cup\ (81/2)S\ \cup\ [-C_*/N_0,C_*/N_0]
$$
for a fixed $C_*$ depending on the past of the anchors. This set has measure $o(1)$ regardless of the number of indices.

For any fixed $K$ the first $K$ steps change $F$ by $o(1)$ in $L^1$ since downward changes have measure $o(1)$ at each step and the means remain $A+o(1)$. Suppose there is a first later index $k$ with $\|F_k-F\|_1>\lambda$. For every $j_0+K\le j<k$ the conditions used above hold, since $M_{j-2}\ge M_{j_0}-\lambda/2\ge A-\lambda$. Thus the entire negative part of $F_k-F$ has integral $o(1)$. The positive part is at most $o(1)$ larger since $M_k\le A+o(1)$. This contradicts the first exit.

Fix this sufficiently large $j_0$. The frozen indicator is constant on finitely many intervals. On each, the means of $F_j$ are between $\delta-o(1)$ and $1-\delta+o(1)$ by the residue and interval tests and overlap consistency. Consequently $\|F_j-F\|_1\ge2\delta-o(1)$ as $j\to\infty$, impossible for $\lambda<\delta$. This proves (1).

The [checks](box_checks.py) test all 518,400 pairs of orders on six labels, the residue arrows and sample rational masses. See [the recorded output](box_checks.txt). A finite search suggested the lemma. The proof uses no numerical search. It does not settle whether a listing satisfying these obstructions can avoid four.
