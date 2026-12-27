# Two separated intervals of ranks with a fixed amount of weight

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Let $B_N=[-N,N]\cap\mathbb Z$. Restrict a one-sided listing of all integers to $B_N$, and write $R_N(n)$ for the position of $n$ in that restriction, starting at one, divided by $2N+1$. We count ordered arithmetic progressions with either sign of the nonzero step.

**Theorem.** Suppose the listing contains no ordered four-term arithmetic progression. There are constants
$$
          0<a<b<1,\qquad \eta>0
$$
and a single increasing sequence of triadic radii $N_i=3^{j_i}\to\infty$ with the following property. For every $\epsilon>0$ there is $k$ so that for all sufficiently large $i$ there are real trigonometric polynomials $w_i^-,w_i^+$, each with at most $k$ frequencies, sum of absolute coefficients at most $k$, and values in $[0,1]$ on the integers, satisfying
$$
 \begin{split}
 \mathbb E w_i^- ,\ \mathbb E w_i^+ &\ \ge\eta,\\
 \mathbb E[w_i^-\,1_{\{R_{N_i}>a\}}]&\le\epsilon\mathbb E w_i^-,\\
 \mathbb E[w_i^+\,1_{\{R_{N_i}<b\}}]&\le\epsilon\mathbb E w_i^+ .
 \end{split}                                                     \tag{1}
$$
Expectations are uniform averages on $B_{N_i}$ of the indicated products. A trigonometric polynomial is a sum of $c_\nu e(\xi_\nu n)$, $e(x)=\exp(2\pi i x)$, with real frequencies. The weights may depend on $i$ and $\epsilon$.

In particular, at every cut of any of these sufficiently large windows, one of these two weights concentrates a fraction at least $1-\epsilon$ on one side. Between ranks $a$ and $b$ both sides have such a weight simultaneously. The lower bound on the means, the gap and the sequence of radii are all independent of $\epsilon$. In [the preceding result](adjacent.md) the means could shrink with the accuracy and the radii could change. Here we permit the coefficient bound to grow with the accuracy. We do not obtain (1) with coefficient mass bounded by one.

The proof uses [the rank paper](../output/pdf/choices.pdf), [the six-label argument with adjacent splits](adjacent.md), and [the transport and first-exit proof](box.md). We explain the changes to each step. The key issue is to compare cuts from different limiting distributions without passing to a sparse sequence before the transport step.

## 1. Capturing linear tests along a subsequence

Start with any sequence of triadic windows tending to infinity. We may pass to a subsequence and represent a uniformly sampled label $n$ by its rank $R_N$ and a point $X_N$ in a countable product $X$ of unit circles. Each coordinate of $X_N$ is a character $e(\xi_N n)$, with the frequency allowed to vary with the window. Include all rational frequencies and $e(n/(4N))$. In particular the limiting data retain the residues and the coordinate $n/N$.

Include also the characters of the two rank predictions in Theorem 1 of the rank paper, for every accuracy $2^{-m}$, $m\ge1$. For each accuracy the number of characters and coefficient mass are bounded independently of $N$. Translate the interval to use that theorem, absorbing constant phases into the coefficients. Pad lists with zeros, using arbitrary placeholders on any finite initial exceptions.

Perform the following closure in countably many rounds, adjoining countably many coordinates in each. For each rational $q\in[0,1]$ and each real trigonometric polynomial $P$ of finitely many existing circle coordinates with rational real and imaginary coefficient parts, include a character achieving
$$
       \sup_{\xi\in\mathbb R}
       \left|\mathbb E(1_{\{R_N\le q\}}-P(X_N))e(\xi n)\right|.    \tag{2}
$$
There is a maximizer by periodicity and continuity. Every such $P$ on the final product occurs at a finite stage. After this construction extract weak convergence of the joint laws to $(X_*,R)$ and convergence of the coefficients at each fixed prediction accuracy. This is possible by compact metrizability and diagonal selection. Write $\mu$ for the law of $X_*$. The marginal law of $R$ is uniform on $[0,1]$.

Almost surely the conditional law of $R$ given $X_*$ has at most two support points. In fact at precision $2^{-m}$ the limiting pair of continuous predictions misses by more than $2^{1-m}$ with probability at most $2^{-m}$, by weak convergence on open sets and convergence of the coefficients. Thus the conditional failure probabilities tend to zero almost everywhere by summability. Three distinct support points would give three separated neighbourhoods of positive conditional probability which two shrinking intervals cannot meet simultaneously.

Write $l(x),h(x)$ for the minimum and maximum of this conditional support, using equal values for singletons. These measurable functions exist by disintegration on compact metric spaces, or by testing the conditional distribution on rational intervals. Since both extrema are atoms of the conditional law and $R$ has no atoms, each extremum has an atomless law.

If
$$
                   \operatorname{ess\,inf}h<\operatorname{ess\,sup}l,          \tag{3}
$$
choose irrational $a<b$ strictly between them. The sets $h\le a$ and $l\ge b$ have positive measures. Approximate their indicators in $L^1(\mu)$ to arbitrary precision by continuous functions in $[0,1]$, then uniformly by real trigonometric polynomials on finitely many coordinates, by Stone–Weierstrass. A linear rescaling gives values in $[0,1]$ everywhere. Substitution of the characters gives the required form of polynomial on the labels. For each chosen precision the expectations and leakages converge by weak convergence, since $R=a,b$ are null events. Take $\eta$ less than half the smaller of the two measures. Taking the approximation error sufficiently small in terms of $\epsilon,\eta$ proves (1) on this same sequence.

## 2. What happens without separation

Assume the theorem fails. Thus for **every** starting sequence we get a subsequence as above on which (3) fails. Then
$$
                  \operatorname{ess\,inf}h=\operatorname{ess\,sup}l=t .
$$
A strict reverse inequality would leave an open interval with no rank mass since the conditional support consists only of its extrema. By atomlessness $0<t<1$ and $l<t<h$ almost everywhere. In particular
$$
              g(x)=\Pr(R\le t\mid X_*=x)\in(0,1)
                         \quad\text{for }\mu\text{-almost every }x .
$$
Let $C_N=1_{\{R_N\le t\}}$ on this subsequence. There are functions $G_N:B_N\to[0,1]$ satisfying
$$
 \begin{split}
   \|C_N-G_N\|_{\rm F}
     &:=\sup_\xi\left|\mathbb E(C_N-G_N)e(\xi n)\right|\longrightarrow0,\\
   \lim_{d\downarrow0}\limsup_N
       \Pr\big(\min(G_N,1-G_N)<d\big)&=0 .                         \tag{4}
 \end{split}
$$

To see this, for any fixed rational-coefficient test $P$ in (2) and rational $q$, the limiting value in (2) is at most
$$
       |q-t|+\int |g-P|\,d\mu .
$$
Indeed, the maximizing character is now one of the coordinates, so the expectation converges and we can condition on $X_*$. Changing the rank threshold to $t$ costs another $|q-t|$ in the limit. Let $q\to t$. Choose such $P_m$ approximating $g$ in $L^1(\mu)$, with values in $[0,1]$ everywhere by rational rescaling. For each fixed $m$ the limiting law of $P_m(X_N)$ is that of $P_m(X_*)$. Take $m$ tending to infinity slowly enough that the Fourier error tends to zero and the laws converge weakly to the law of $g(X_*)$. For instance require closeness within $1/m$ in a metric for weak convergence to the law for the fixed $m$, and Fourier error below $\int |g-P_m|\,d\mu+1/m$. The functions $G_N=P_m(X_N)$ then give (4) by the closed-set bound for weak convergence and $0<g<1$ almost everywhere.

For any fixed residue class in a fixed positive-length interval of the scaled coordinate $n/N$, both parts of this cut have proportions bounded below by a positive constant on the subsequence. This follows directly by weak convergence and $0<g<1$, since the set is visible in $X_*$ with positive measure and null boundary in the scaled coordinate. Residues can be tested by finite Fourier expansion.

## 3. Classification when the two masses are positive in probability

We show that the cut in Section 2 admits, at every fixed depth, a binary order on the signed residues on its first part and the reverse order on its other part, up to $o(N)$ deletions along this subsequence. A binary order picks one preferred child at each node of the residue tree modulo powers of two. At a fixed depth only comparisons across different leaves are prescribed.

In [the preceding classification with adjacent splits](adjacent.md), the projected masses of both parts were bounded below by a fixed constant off sets of vanishing measure. Condition (4) allows the lower bound to depend on a small error budget. Here are details ensuring that the loss from that budget is charged only once.

Fix a small $\sigma>0$. Choose $0<d<1/8$ so that for all sufficiently large $N$ on the subsequence both $G_N$ and $1-G_N$ are at least $4d$ except on a common fraction at most $\sigma$. Choose $J$ with $1/(dJ)\le\sigma$, and divide each part in rank order into $J$ bins as equally as possible. Use the simultaneous decomposition in Sections 3 and 4 of the rank paper. Write $P_D$ for the projected mass of part $D=L,H$ on the horizontal space and $P_i$ for the masses of its bins. The parameters of that decomposition can now be chosen as accurately as needed for these fixed $d,J,\sigma$.

In the rest of this section, errors written as $o(1)$ in the decomposition estimates can be made arbitrarily small for fixed $d,J,\sigma$ and fixed cutoff tolerances by first choosing the regularity parameters, then taking the windows large. We take a diagonal sequence at the end. In particular the fraction of labels on which $P_L$ is below $2d$ is at most $4\sigma+o(1)$, where the additional error can be made arbitrarily small at this stage. Test against a Lipschitz ramp $\phi$ equal to one up to $2d$ and zero from $3d$ on, evaluated on $P_L$ at the sampled horizontal coordinate. With errors as small as prescribed,
$$
  4d(\mathbb E\phi-\sigma)
     \le\mathbb E G_N\phi
     =\mathbb E C_N\phi+o(1)
     =\mathbb E P_L\phi+o(1)
     \le 3d\mathbb E\phi+o(1).
$$
The equalities use the exponential approximation of the Lipschitz horizontal test, (4) and one-form equidistribution as in [the proof with fixed lower bounds](box.md). The same bound holds for $H$.

Off the labels with either mass below $2d$, the third-largest-mass estimate and one-form equidistribution give one maximizing bin in each part with conditional weight as close to one as prescribed, apart from an arbitrarily small exceptional set. More explicitly the continuous sum of all projected bin masses except the largest two can be made arbitrarily small in mean. If that sum is below $\rho d$, where $\rho<1/2$, the two largest bins include one of each part and their individual deficits from their respective part masses are below $\rho d$. Use these maximizing bins for the auxiliary orders, breaking ties by numerical value. At other labels the assignments may be arbitrary. The selected bin in the true part agrees with the actual bin off $O(\sigma)$ of the labels. Indeed test the indicators of the true bins against the normalized weights of [the finite classification](classification.md) with denominator floored at $d$. Their summed correlation agrees up to arbitrarily small error with the mean of the sum of $P_i$ times the weights on the labels. The latter is at least $1-O(\sigma)-O(\rho)$, and each true bin with an incorrect selection on the good set loses at least $1-\rho$ there. Take $\rho\le\sigma$. Each auxiliary bin occupies $O(\sigma)$ of the labels, since on good labels where it wins it has projected mass at least $d$ and its total mean is at most $1/J+o(1)$.

For the transfer of the two split rules in [the six-label proof](adjacent.md), take $\delta'=d$, $\tau=d/20$. Discard progressions hitting a bad label once, at cost $O(\sigma N^2)$. In each horizontal test insert a Lipschitz cutoff on both part masses at every site, zero when either mass is at most $d$ and one when both are at least $2d$. Also insert a cutoff on each selected weight, zero up to $1-2\rho$ and one from $1-\rho$ on. On the support, the chosen bins lose at most $2\rho$ each from their part masses. Choose $\rho$ sufficiently small in terms of $d,\tau,\sigma$. For the sum-of-masses rule, the ramp on the sum used in that proof now gives the lower bound $1+\tau/2-8\rho>1$ on the sum of the four bin masses on its support. Thus the positivity lemma applies with parameter $\min(d-2\rho,\tau/2-8\rho)>0$. For two consecutive splits the sum of the vertical integrals is at least $(d-2\rho)^3-2\rho>0$. Indeed the deficits at the changing site are at most $2\rho P_L$ and $2\rho P_H$, hence at most $2\rho$ in total, and the other three coordinates are jointly Haar independent. The fixed-bin true counts vanish. Hence the horizontal integrals of these cutoffs, and so their four-form label counts, are arbitrarily small by the same counting comparison. The cutoffs vanish off the required mass and bin conditions. There is no $O(\sigma)$ term per bin assignment. Take the counting errors small enough after $J$ is fixed to sum over all assignments. Ties in each run cost $O(\sigma N^2)$ in total by the maximal auxiliary bin size.

We may thus let $\sigma$ tend to zero sufficiently slowly. The two auxiliary orders satisfy the two split rules outside $o(N^2)$ progressions with common masses on shared sites. As in the preceding six-label proof this gives few triples on short interior intervals, hence binary separation at each fixed depth and opposite choices in the two orders. Remove any bins straddling a boundary between retained leaves, at cost $o(N)$ for each fixed depth, and the incorrect selections. This proves the claimed classification on the subsequence.

## 4. A single cut on every window

We need the tree conclusion on consecutive scales even though the threshold in Section 2 can depend on the subsequence. For each fixed depth $m$ minimize the fraction of labels deleted to achieve opposite trees at that depth, allowing all choices of cut and tree. This minimum tends to zero on the full sequence of triadic radii. Otherwise start Section 1 on a sequence where it stays bounded away from zero and apply Sections 2 and 3.

Choose the largest $m\le\log N$ with minimum at most $1/m$ and take minimizing data there, making arbitrary choices for small windows with no such $m$. In this way we have a cut with indicator $D_N$ on every window and trees of depths tending to infinity, satisfying the ordering outside $o(N)$ deletions. Call undeleted labels regular.

**Comparison of cuts.** From every sequence of indices tending to infinity we can extract a subsequence as in Sections 1 and 2. On this subsequence
$$
                       \mathbb E|D_N-C_N|\longrightarrow0.          \tag{5}
$$
In fact, fix a depth $m$. Every leaf has a positive proportion of each bit of $C_N$ in the limit, even after the deletions for $D_N$. If the cut for $D_N$ comes first, the added regular labels form an initial segment of the later branch for $D_N$. This segment cannot contain an entire leaf of that branch. That would put every regular label of the leaf, including its earlier branch, into $C_N$. So the difference uses at most one leaf outside the deletions. If the cut for $D_N$ comes second, apply the same argument to the terminal segment of its earlier branch lost on passing back to $C_N$. A whole such leaf would have no regular labels in $C_N$. Thus the upper limit in (5) is at most $2^{-m}$ for every fixed $m$.

Consequently, on the extracted subsequence, (4) holds with $D_N$ in place of $C_N$. Also, on the full triadic sequence, in each fixed residue class in each fixed positive-length subinterval of $[-1,1]$ in scaled coordinates, the lower limits of the proportions of both bits of $D_N$ are positive. Otherwise extract from a sequence violating this and apply (5) and the last paragraph of Section 2. We need the models $G_N$ only on a subsequence which will be chosen later.

The orientations stabilize at every fixed depth. In a node with preferred child $P$ and other child $Q$, the order of regular labels in that node is
$$
                            P_L,\ Q_L,\ Q_H,\ P_H ,
$$
where $L,H$ denote the parts with $D_N=1,0$. On passing to the next window, the overlap retains regular representatives of all four blocks, by the positive lower limits and $o(N)$ deletions at both radii. A reversal would exclude the order $P,Q,P$ there. Regular labels of the preferred child also keep their bit on the overlap by comparison with a common regular label of the other child. This proves stabilization and consistency up to $o(N)$ errors.

## 5. Selecting the windows on which to use the models

Apply the section [Transport at high density](box.md#transport-at-high-density) with $D_N$ for the cut. For clarity we recall the estimates and their hypotheses. Now $P,Q$ are the children at the root, $W,X$ the preferred and other children of $P$, and $W'$ the preferred child of $X$. For each of the four residues $r\bmod 8$ in $P$ write $m_j(r)$ for the mean bit in the class in $B_N$, $N=3^j$. The only inputs for transport are the stabilized orders, overlap consistency, avoidance and the finite past of each fixed anchor. In particular for $x\in P$, $b_0\in Q$ fixed, or $x\in W$, $b_0\in X$ fixed, we have
$$
                  D_N(x)\le D_{3N}(3x-2b_0)
$$
outside $o(N)$ exceptions in $B_N$. Otherwise $b_0,x,2x-b_0,3x-2b_0$ occur in this order. The three anchors $b_0,b_0-4,b_0-8$ cover the target residue up to boundary terms. Each class can reach each class in exactly two steps. The first family of arrows goes between $W$ and $X$ in either direction and the second interchanges the two classes in $W$.

Put $A=\limsup_j\max_r m_j(r)$. Take an increasing sequence of starts $j_0$ two steps after near maxima, so all four $m_{j_0}(r)$ tend to $A$. **Extract once from these starts** as in Section 4 to have (4) for $D_{N_0}$ with $N_0=3^{j_0}$. Choose a fixed $0<d_*<1/2$ so that at every sufficiently large selected start the fraction with $G_{N_0}$ outside $[d_*,1-d_*]$ is at most $10^{-4}$. No such bound between selected starts is needed.

Use $r_0\subset W$, $r_1=W'$ and $0\le c<4$ with $2c\equiv3r_0-r_1\bmod8$. Thus $c\in Q$ and $2c\equiv3r_1-r_0\bmod8$ since $r_0-r_1\equiv2\bmod4$. For **every** $j$ on the tail form $F_j$ on $I=[-1,1]$ with value $D_{27N}(x)$ on the cells
$$
            [(x-c)/N,(x-c+8)/N),\qquad x\equiv r_{j\bmod2}\pmod8 .
$$
Use the cell containing the right endpoint there. Put $M_j=\tfrac12\int_I F_j$. We have $M_j=m_j(r_{j\bmod2})+o(1)$ and the downward changes $F_j=1,F_{j+1}=0$ have measure $o(1)$ by the three anchors with $b_0=c$. If $j\ge j_0+2$ and $M_{j-2}\ge A-\lambda$, the estimate (4) of [the transport proof](box.md#transport-at-high-density) gives, for $R=27N,81N$,
$$
                 \sum_{n\in P\cap B_R}|D_R(n)-F_j(n/R)|
                       \ll \lambda N+o(N).                       \tag{6}
$$
Indeed the class means from $j$ through $j+6$ are $A+O(\lambda)+o(1)$ by the two-step property. This bounds the number of unequal bits across each fixed transport arrow. Comparing arrows from a common input controls shifts by four and then two in $P$ as in that proof. Iterating the arrows three or four times and correcting bounded even displacements yields (6). None of these estimates uses a lower bound for $G$.

## 6. Freezing and returning to the selected starts

At each selected start freeze $F=F_{j_0}$. Define $T$ on its cells by replacing $D_{27N_0}(x)$ with $G_{N_0}(x)$, using $1/2$ if $x\notin B_{N_0}$. Then
$$
 \sup_{\xi\in\mathbb R}\left|\int_I (F-T)(v)e(\xi v)\,dv\right|=o(1),
 \qquad |\{v\in I:T(v)\notin[d_*,1-d_*]\}|<0.002 .                \tag{7}
$$
For the first assertion use the consistency of the bits in $P$ across three scales, expand the residue indicator by eight characters and integrate over equal cells of length $8/N_0$, dropping at most a bounded number of boundary cells. For the second, even putting every exceptional label in the selected residue costs at most $8(2N_0+1)10^{-4}/N_0$ in length.

For $|z|\le1/4$ take $t$ uniform on $[-1/8,1/8]$. Test the two patterns $(1,0),(0,1)$ at slopes $1,3$ and the pattern $u\ne v=w$ at slopes $-1,1,2$, where the bit for slope $s$ is $F(z+s t)$. Let $S$ consist of the centres where any of these three probabilities is below $d_*^3$. Then $|S|=o(1)$ along the selected starts. In fact, for independent bits with probabilities $T(z+s t)$ at fixed $z,t$, at least a fraction $1-3\cdot4\cdot0.002=0.976$ of the directions have all the required probabilities in $[d_*,1-d_*]$, for each test separately. This follows by the nonzero integer slopes and (7). Thus the averages are at least $0.976d_*^2$ for the pairs and $1.952d_*^3$ for the third test, all strictly above $d_*^3$. The error in replacing the actual tests by these averages tends to zero in $L^2(dz)$ by the two-site Fourier estimate in [the profile proof](frozen.md) applied to (7), using
$$
                 2\,1_{u\ne v=w}=1_{u\ne v}+1_{u\ne w}-1_{v\ne w}.
$$

We detail why the remaining estimates of [the first-exit proof](box.md#anomalous-labels-and-a-fixed-exceptional-set) now apply. Fix $\kappa<d_*^3/1024$ positive. Use the final two leaves in $P$ in the earlier tree at a fixed depth at least four chosen so their combined size is below $\kappa|B_R|$. Use regular labels of the penultimate leaf in both parts as thresholds at each $R=27N,81N$. They exist on the full tail by Section 4. A $Q$ label outside these thresholds or a $W,W'$ label between them is anomalous. For such a centre $|x|\le R/8$, one of the three tests with bits $D_R$ and the step residue specified in that proof has frequency at most $256\kappa+o(1)$. This uses only the ordered blocks and the size of the two leaves. The small error is uniform in the centre.

When $j\ge j_0+K$, $K\ge3$, $\|F_j-F\|_1\le\lambda$ and $M_{j-2}\ge A-\lambda$, the difference from the corresponding continuous test at any $|z-x/R|\le C/R$ is
$$
                     O_{\kappa,C}(\lambda+N_0/N)+o(1)
$$
for any fixed sufficiently large $C$. Use (6), the common mesh $1/N$ for the two step functions, and the $O(N_0)$ jumps of $F$, as in the cited proof. Thus every such $z$ is in $S$ when $\lambda<d_*$ is sufficiently small, $K$ sufficiently large and finally the selected start sufficiently late.

Every downward change in such a step requires an anomalous label or a label in the finite past of a fixed anchor. Indeed the child of the cell at $x$ is represented by $3x-2b_i$, $b_i=c-4i$, $i=0,1,2$. Without these exceptions the comparisons at $x$ at both scales agree by a common nonanomalous $Q$ label, and a downward change would put $b_i,x,2x-b_i,3x-2b_i$ in that order. The scaled centres in question differ by $O(1/R)$ from $v/27,v/81,2v/81,v/27$ for the cell variable $v$. All downward changes in all such steps therefore lie in the same set
$$
               27S\cup81S\cup(81/2)S\cup[-C_*/N_0,C_*/N_0],
$$
of measure $o(1)$ as the selected start grows, with $C_*$ fixed. The first $K$ steps change $F$ by $o(1)$ in total, since downward changes are negligible and the means remain $A+o(1)$ for any fixed number of steps. Up to the first exit from $\|F_j-F\|_1\le\lambda$, the mean condition holds by $M_{j_0}=A+o(1)$ and the factor $1/2$ in $M_j$. Hence even at that exit the negative part of the change has integral $o(1)$ and the positive part at most $o(1)$ more by the upper bound $M_j\le A+o(1)$ on the tail. This rules out an exit.

Finally fix one sufficiently late start and its $F$. Return to **later selected starts** $j$, with their own models $T_j$ as in (7). Since $F$ is an indicator constant on finitely many intervals,
$$
 \|F_j-F\|_1-\|T_j-F\|_1
             =\int_I(F_j-T_j)(1-2F)=o(1).
$$
Indeed approximate the fixed multiplier in $L^1(I)$ by finite exponential sums and use (7). Yet $\|T_j-F\|_1\ge(2-0.002)d_*$, contradicting the absence of an exit. This proves (1).

The assertion supplies two regions of positive mass with separated ranks. It leaves open how the ranks at the intervening labels are ordered, and whether such a listing exists.

## Finite checks

[The program](separated_checks.py) enumerates small leaf populations and admissible comparisons of cuts, and checks rational examples of the mass and probability bounds. See [the recorded output](separated_checks.txt). These checks are independent of the limiting argument.
