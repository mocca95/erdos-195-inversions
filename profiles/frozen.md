# A Fourier obstruction at every interior cut along a common subsequence of scales

This proof builds on [classification.md](classification.md) and the elementary witnesses and triadic geometry of [triadic.md](triadic.md). The argument below replaces the summability assumption. It does not exclude a listing whose cuts always have large coefficients.

**Claim.** Fix $0<c<1/2$. Suppose a listing of all integers in order type $\omega$ contains no ordered arithmetic fours in either direction. For sufficiently large $N$, on $B_N=[-N,N]\cap\mathbb Z$ define
$$
 \beta_N=\min_{L}\frac{1}{2N+1}\sup_{\xi\in\mathbb R}
  \left|\sum_{n\in B_N}(1_L(n)-a)e(\xi n)\right|,
 \qquad a=|L|/(2N+1),
$$
where $L$ ranges over initial segments in the restricted order with $c\le a\le1-c$. Then
$$
                       \limsup_{j\to\infty}\beta_{3^j}>0.       \tag{1}
$$

## 1. Qualitative consequences

Assume instead $\beta_{3^j}\to0$. For $N=3^j$ use minimizing cuts and write $C_N=1_{L_N}$, $a_N=|L_N|/(2N+1)$, $H_N=B_N\setminus L_N$, and $r_N(x)$ for normalized rank. By [the finite classification](classification.md) and the overlap argument in [triadic.md](triadic.md), one has a fixed binary tree up to any fixed depth, with the opposite order in $H_N$, apart from $o(N)$ deletions. The proportions of $L_N$ in any fixed positive-length scaled interval and any fixed residue class are $a_N+o(1)$. Within any fixed binary node with preferred child $P_*$ and other child $Q_*$ the regular labels occur as
$$
                  (P_*)_L,\ (Q_*)_L,\ (Q_*)_H,\ (P_*)_H.        \tag{2}
$$
At the root write $P,Q$ for the two parities. Let $W,X$ be the preferred and other children of $P$ modulo four. Let $W'$ be the preferred child of $X$ modulo eight.

We first record that a single scalar profile represents the colours throughout $P$. For every fixed $b_0\in Q_*$,
$$
             C_N(x)=C_N(3x-2b_0)                                   \tag{3}
$$
for all but $o(N)$ labels $x\in P_*$ with $x,2x-b_0,3x-2b_0\in B_N$. In fact $2x-b_0\in Q_*$ and $3x-2b_0\in P_*$. A change from one to zero would give $b_0\prec x\prec2x-b_0\prec3x-2b_0$ except for $o(N)$ labels by (2) and the finite past of $b_0$. The numbers of ones at the two sites differ by $o(N)$ by Fourier uniformity, since each site ranges over a fixed residue class in a scaled interval with endpoints displaced by $O(1)$. This proves (3).

Apply (3) at the root for $b_0$ and $b_0-2$. Their last sites differ by four. Varying $b_0$ through three fixed representatives of $Q$ modulo three covers all $P$ labels as last sites, up to $O(1)$ boundary omissions. Thus $C_N(z)=C_N(z+4)$ for all but $o(N)$ applicable $z\in P$. To connect $W$ and $X$, take $x\in W$ and apply (3) both with a fixed $b_1\in X$ inside the node $P$ and with a fixed $b_0\in Q$ at the root. The first last site belongs to $W$, the second to $X$, with displacement two modulo four. Vary $b_1$ through three representatives modulo three so that the first last sites cover $W$ up to $O(1)$ boundary omissions. The already proved translation by four allows any bounded adjustment by a multiple of four. It follows that
$$
             C_N(z)=C_N(z+2)                                      \tag{4}
$$
apart from $o(N)$ applicable $z\in P$. On $W$ this follows from the comparison just given, and on $X$ by reversing it and using translation by four. Hence any fixed bounded even shift is allowed. All comparisons here involve only finitely many fixed anchors.

Choose residues $r_0,r_1$ modulo eight inside $W,W'$ respectively. Choose the unique $b\in\{0,1,2,3\}$ with $2b\equiv3r_0-r_1\pmod8$. This implies $b\in Q$ and $2b\equiv3r_1-r_0\pmod8$. Let $F_j$ on $[-1,1]$ have the constant value $C_N(x)$ on the cells
$$
                   [(x-b)/N,(x-b+8)/N),\qquad x\equiv r_{j\bmod2}\pmod8,
$$
using zero if $x$ is outside the window. Extend by zero off $[-1,1]$. By (4), for all but $o(N)$ labels of $P$, $C_N(n)=F_j(n/N)$. In fact any point $t$ with $Nt$ within a fixed bounded distance of such a label uses only a bounded even shift, after allowing $o(N)$ further exceptional labels.

We shall use
$$
 \int_{-1/3}^{1/3}|F_j(3t)-F_j(t)|\,dt=o(1),                 \tag{5}
$$
$$
\|F_{j+1}-F_j\|_{L^1([-1,1])}=o(1),                         \tag{6}
$$
$$
\sup_{\xi\in\mathbb R}
  \left|\int_{-1}^1 (F_j(t)-a_N)e(\xi t)\,dt\right|=o(1).   \tag{7}
$$
For (5), combine (3) and (4) since the labels for $t,3t$ have the form $x,3x+O(1)$. For (6) use (5) at scale $3N$, and $F_j(t)=F_{j+1}(t/3)$ up to $o(1)$ in mean. The latter follows since colours of $P$ agree on overlaps except at $o(N)$ labels by (2), and the representatives of the two cells are within bounded distance. For (7), integration over full cells gives a common multiplier of modulus at most $8/N$ times the exponential sum restricted to one residue modulo eight. Boundary cells cost $O(1/N)$. The restriction uses a finite Fourier expansion.

## 2. A fixed exceptional set for a stretch of scales

Fix a small $\kappa>0$ depending only on $c$ and put
$$
                   l_N=a_N/2-\kappa,\qquad h_N=1-(1-a_N)/2+\kappa.
$$
Call a centre $y\in Q$ anomalous if $r_N(y)\le l_N$ or $r_N(y)\ge h_N$. Call $x\in W\cup W'$ anomalous if $l_N\le r_N(x)\le h_N$. Throughout the paper $e(t)=\exp(2\pi i t)$. We use only centres with absolute value at most $N/8$. The two witness arguments of [triadic.md](triadic.md) give the following concrete implication. Fix $\epsilon>0$ sufficiently small depending only on $c$. For every anomalous centre $x$, some one of a fixed finite collection of pair tests fails. In a test, $|d|\le N/8$ ranges in a single fixed residue class modulo a fixed $q$ and
$$
               C_N(x+s d),\quad C_N(x+t d)
$$
are tested for frequencies of pairs of bits within $\epsilon$ of independent Bernoulli variables of parameter $a_N$. Here $s,t$ are nonzero and distinct in $\{-1,1,2,3\}$ and both moving arguments always belong to $P$. The number of tests and the moduli depend at most on $c$.

For clarity, for a centre in $Q$ take $x+d$ in a sufficiently small fixed final leaf $U$ of $P$ in the $L$ order with relative size less than $\kappa/4$. Use the pair $x+d,x+3d$. A normal pair count yields a four starting at the centre, or its reversal, by (2) and the placement of $U_L,U_H$ just inside the two thresholds. For a centre in $W,W'$ take $d\equiv2\pmod4$, $d\equiv4\pmod8$ respectively, and write $u,v,w$ for the bits at $x-d,x+d,x+2d$. If $u\ne v$ then $w=u$ except on $O(\kappa N)+o(N)$ steps, since otherwise one of the two orientations gives a four. Here the two sibling sites use their true side of the centre outside at most $2\kappa|B_N|+o(N)$ labels. This conflicts with all three pairs having disagreement frequencies within $2\epsilon$ of $2a_N(1-a_N)$, since $\{u\ne v\}\triangle\{w\ne v\}=\{u\ne w\}$. All losses use only injective moving sites. Fix first $\kappa$, then the finite leaf test and $\epsilon$.

Let $J=[-1/32,1/32]$. Freeze a large starting index $j_0$, $N_0=3^{j_0}$, $F=F_{j_0}$, $a=a_{N_0}$. For each of the above pairs $s,t$, form the continuous-centre test at $z$ with $|z|\le 1/4$, sampling the pair of bits
$$
                  F(z+s v),\qquad F(z+t v),\qquad
                  v\ \text{uniform on }[-1/8,1/8].
$$
Let $S$ consist of the centres where at least one test gives a pattern frequency differing from the independent parameter-$a$ law by more than $\epsilon/3$. Then
$$
                            |S|=o_{j_0\to\infty}(1).             \tag{8}
$$
Indeed $f=(F-a)1_{[-1,1]}$ has Fourier transform uniformly $o(1)$ by (7). For $g=f$ or $g=1_{[-1,1]}$, the averages over $v$ of $f(z+s v)g(z+t v)$ tend to zero in $L^2(dz)$ on the specified centres. To see it, embed the calculation in a circle of period $20$, extending functions by zero on the fundamental interval. Approximate the weight of $v$ to arbitrary fixed $L^1$ accuracy by a finite exponential sum. For each frequency $m$ the output at frequency $k$ is a product $\widehat f(u)\widehat g(w)$ where $u+w=k$, $su+tw=-m$, or zero if there is no integral solution. The solution is unique and the values of $w$ are distinct as $k$ varies. Thus the squared norm is at most $\|\widehat f\|_\infty^2\|g\|_2^2$. The linear terms use the same calculation with $g=1_{[-1,1]}$, reversing the sites if needed. This proves (8).

There are constants $\eta>0$ small and $K$ a large positive integer, depending on $c$ and the fixed anchors only, such that for every $j\ge j_0+K$ satisfying
$$
                      \|F_j-F\|_{L^1(J)}\le 2\eta,             \tag{9}
$$
any anomalous centre $x$ at that scale obeys
$$
           z\in S\quad\text{whenever } |z-x/N|\le D/N,          \tag{10}
$$
where $D$ is any fixed constant chosen in advance large enough for the subsequent cell comparisons. The choice of $K$ may depend on $D$. We may take $D=|b|+32$ in Section 3.

To check this, (5) iterated four times implies
$$
           \|F_j-F\|_{L^1([-1,1])}\le 81\cdot2\eta+o(1).
$$
All $o(1)$ terms here tend to zero uniformly in $j\ge j_0$ as $j_0$ grows. Also $|a_N-a|\ll\eta+o(1)$ by (7). On the integer sites in $P$,
$$
          \sum_{n\in P\cap B_N}|C_N(n)-F(n/N)|\ll \eta N+o(N).
$$
Indeed $F_j$ and $F$ are constant on the same fine mesh of width $1/N$ since $N_0\mid N$, so this follows from (4) and the preceding norm bound. With half-open cells the sampled sum of $|F_j-F|$ over all the labels is at most $N\|F_j-F\|_1+1$, allowing for the right endpoint. Replacing the two moving tests by $F$ therefore costs $O_q(\eta)+o(1)$ in frequencies for every centre, using injectivity. Passing from the discrete step class to the continuous integral with $z=x/N$ costs $O_q(N_0/N)$, because the frozen test is constant between $O(N_0)$ jumps. Moving the centre by $D/N$ costs $O_D(N_0/N)$ as well, by the same jump count and nonzero slopes. Taking $\eta$ small, then $K$ large, then $j_0$ large proves (10).

## 3. Confining all downward changes

Suppose (9) holds for two successive indices $j,j+1$ with $j\ge j_0+K$. If $v\in J$ lies in the parent cell for $x$, the three child cells are precisely those for
$$
      z_i=3x-2b+8i,\qquad y_i=2x-b_i,\qquad b_i=b-4i,\qquad i=0,1,2,
$$
where $z_i$ denotes the child label and $y_i$ the intervening $Q$ label. Indeed $z_i-b=3(x-b)+8i$. For large $j_0$ all these tests are in the inner windows of the relevant scales. A downward change $F_j(v)=1,F_{j+1}(v)=0$ requires at least one of the following.

* The centre $x$ is anomalous at radius $N$ or at radius $3N$.
* The centre $y_i$ or $z_i$ is anomalous at radius $3N$ for the selected child.
* $x$ does not follow one of the three fixed anchors $b_i$.

In fact if $x$ is nonanomalous at both scales, its branch assignment agrees by comparison with any $Q$ label nonanomalous in both windows. Such a label exists by the qualitative structure on overlaps, or by the pair test estimate in triadic.md. The absence of all the anomalies gives $x\prec y_i\prec z_i$ by the two thresholds, so $b_i\prec x$ is impossible.

The normalized centres just listed differ from $v,v/3,2v/3,v$ respectively by at most $D$ times the mesh of their own scale. In fact $D=8$ suffices. Write $v=(x-b+u)/N$ with $8i/3\le u<8(i+1)/3$ on child $i$. The four signed differences, multiplied by their own radii, are $b-u,b-u,b+4i-2u,b+8i-3u$, all of modulus at most eight. Hence the first two alternatives put $v$ in the fixed set
$$
                         S\cup 3S\cup(3/2)S.
$$
The last alternative puts $v$ in $[-C/N,C/N]$ for a fixed finite constant $C$ depending on the past of the three anchors. Consequently on **any** interval of indices starting at $j_0+K$ throughout which (9) holds, the union of all the downward-change sets in $J$ has measure $o_{j_0\to\infty}(1)$, independently of the length of the interval. This avoids summing errors over scales.

## 4. Closing the argument

Choose $j_0$ along a subsequence so that $a_{N_0}$ tends to $\limsup_j a_{3^j}$. Hence
$$
   \int_J (F_j-F)\le o(1)\quad\text{uniformly for }j\ge j_0,
$$
by Fourier uniformity on the fixed interval $J$. By (6), the first $K$ steps change $F$ by $o(1)$ in $L^1$. If there is a first later index where $\|F_j-F\|_{L^1(J)}>\eta$, the norm there is still at most $2\eta$ by (6). Section 3 therefore applies through that index. The negative part of $F_j-F$ has integral $o(1)$ by confinement and the first $K$ steps. The positive part is at most $o(1)$ larger by the integral comparison. This contradicts the choice of the index. We have proved $\|F_j-F\|_{L^1(J)}\le\eta$ for every $j\ge j_0$.

Fix such a sufficiently large $j_0$. The frozen $F$ is an indicator of a finite union of intervals in $J$. As $j\to\infty$, Fourier uniformity on these fixed intervals gives
$$
 \int_J|F_j-F|
        =(1-a_{3^j})\int_J F+a_{3^j}\int_J(1-F)+o(1)
        \ge c|J|+o(1).
$$
Taking $\eta<c|J|/2$ in the initial choice gives the contradiction and proves (1).

## Scope and the order of the limits

The lower bound in (1) may depend on the listing. The last argument freezes $j_0$ in **one** listing and only then lets $j$ grow. Testing against the frozen profile uses a fixed finite number of intervals that can be as large as $O(3^{j_0})$. In a sequence of listings with small positive limiting discrepancies it is possible to select $j_0$ near the corresponding upper limit of the densities, but the number of intervals would vary with the listing. Nothing in that argument bounds the discrepancy against this varying test by a quantity tending to zero.

Here is a concrete obstruction to that last inference for profiles alone. For integer $k\to\infty$ put
$$
 V_k(t)=1_{\{\operatorname{sgn}(t)\cos(2\pi k\log_3|t|)>0\}},
              \qquad 0<|t|\le1.
$$
Replace the function on $|t|<1/k$ by $1_{t>0}$ to give a finite union of intervals. The mean is exactly $1/2$, the dilation discrepancy in (5) is $O(1/k)$, and
$$
        \sup_\xi\left|\int_{-1}^{1}(V_k-1/2)e(\xi t)\,dt\right|=o(1).
$$
For the last assertion work on $[\gamma,1]$ for any fixed $\gamma>0$. Approximate the sign of a cosine by a fixed zero-mean trigonometric polynomial except on arbitrarily small phase intervals around its zeros. Those phase intervals have asymptotically their natural measure by the same nonzero-mode estimate below, applied at $\xi=0$ and then by continuous approximation. For each fixed nonzero harmonic $m$ the phase $mk\log_3 t+\xi t$ has monotone derivative with second derivative of magnitude $\gg_{m} k$. The set where the first derivative has magnitude at most $\sqrt{k}$ has length $O_m(k^{-1/2})$, and integration by parts on the other intervals gives $O_m(k^{-1/2})$ as well, uniformly in $\xi$. Reflect and let $\gamma$ decrease to zero. This proves the assertion. Taking $F_{k,j}=V_k$ at every index $j$ gives perfectly stationary profiles satisfying the small-error versions of (5)–(7) as $k$ grows. Yet testing against their own frozen intervals detects them perfectly. These functions are only a limitation of the final inference, and do not purport to arise in a four-free listing.

## Finite checks

Run `python3 -B profile_checks.py` from this directory and compare [the recorded output](profile_checks.txt). The [standard-library script](profile_checks.py) verifies the residue covers, comparison orientations, all sixteen choices of the alternating residue pair, rational cell subdivisions, displacements and the exclusion by pairs. In particular with $u,v,w$ as in Section 2 the indicator of a forbidden pattern is exactly
$$
       \tfrac12(1_{u\ne v}+1_{u\ne w}-1_{v\ne w}).
$$
The finite checks do not certify the regularity or limiting arguments.
