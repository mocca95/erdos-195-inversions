# Divergence of the weakest interior linear Fourier obstruction

This supplementary argument uses the finite classification in [classification.md](classification.md) and its cited inputs. No rate of convergence in that classification is needed.

**Theorem.** Suppose a listing of all integers in order type $\omega$ contains no ordered arithmetic four, for either sign of the common difference. Restrict its order to $B_N=[-N,N]\cap\mathbb Z$. Fix $0<c<1/2$. For any initial segment $L$ in that restriction with $a=|L|/|B_N|$ in $[c,1-c]$, put
$$
 D_N(L)=\frac1{|B_N|}\sup_{\xi\in\mathbb R}
    \left|\sum_{n\in B_N}(1_L(n)-a)e(\xi n)\right|.
$$
Let $\beta_N$ be the minimum over these segments whenever the family is nonempty. Then
$$
                  \sum_{j\text{ sufficiently large}} \beta_{3^j}^2=\infty. \tag{1}
$$
In particular there are arbitrarily large $j$ where every such cut has a coefficient larger than $|B_{3^j}|/(\sqrt j\log j)$, since the squares of the normalized bounds are summable.

## Qualitative structure in overlapping windows

Argue by contradiction to (1), choosing for every sufficiently large $N=3^j$ a minimizing cut. Write $a_N$, $L_N$, $H_N$, $\delta_N=\beta_N$ for its density, initial set, complement and normalized Fourier supremum. In particular $\delta_N\to0$. For any integer $x$, let
$$
 r_N(x)=|\{y\in B_N:y\preceq x\}|/|B_N|.
$$
When $x\in B_N$ this is its normalized position. For a fixed label it tends to zero by finiteness of the past.

By Fourier uniformity, the proportions of $L_N$ in any fixed positive-length subinterval in scaled coordinates and any fixed residue class are $a_N+o(1)$. This follows by approximating the interval in mean from above and below by fixed trigonometric polynomials in $n/N$, using a circle of period greater than two in that variable. Residue indicators have finite Fourier expansions. The same conclusion holds for any finite collection of intervals and classes.

By the finite classification, to any fixed depth the orders on $L_N,H_N$ become binary and opposite after deleting $o(N)$ labels. Within a node, if the two children are $P,Q$ with $P$ preferred in $L_N$, the order in that node is
$$
                 P_L,\ Q_L,\ Q_H,\ P_H. \tag{2}
$$
All fixed-depth choices stabilize. In the overlap $B_N\subset B_{3N}$ keep labels regular for both windows. Each of the four blocks of the smaller window has positive relative size on that overlap. The preferred child cannot change because a triple from $P_L,Q,P_H$ would be impossible in the other window with $Q$ preferred. This works independently at every node at a fixed depth. Also a regular $P$ label has the same branch assignment in the two windows, by comparison with any regular $Q$ label in the overlap. Applying this last fact to the root and using uniformity on residue classes gives
$$
                        a_N-a_{3N}=o(1).
$$
Henceforth $P,Q$ denote the stabilized preferred and other root parities.

## A quantitative pair test

For nonzero integers $s,t\in\{-2,-1,1,2,3\}$ with $s\ne t$, let $x$ range over $|x|\le N/8$ and let $d$ range over $|d|\le N/8$ in any fixed class modulo $q$, where all sites $x+sd,x+td$ lie in $B_N$. We use only $s,t\in\{-2,-1,1,2,3\}$ and fixed $q$. For any fixed tolerance $\epsilon>0$, except for $O_{s,t,q,\epsilon}(\delta_N^2 N)$ centres $x$, the two branch indicators at these sites have joint frequencies within $\epsilon$ of independent Bernoulli variables of parameter $a_N$. The bound also holds when the residue constraint depends on $x$ through $x\bmod q$, by taking a finite union. The interval for $d$ may be replaced by any one fixed box of length proportional to $N$ in the stated range.

Here are details. Put $f=(1_{L_N}-a_N)1_{B_N}$ and use a cyclic group of prime order $p$ between $100N$ and $200N$, so all small-coefficient integer equations in this calculation do not wrap on the supports. Normalize Fourier coefficients and all group averages by $p$. For a test $h(d)$ given by the interval and residue restriction, approximate it in normalized $L^1$ to a sufficiently small fixed accuracy by an exponential polynomial in $d\bmod p$ with coefficient mass bounded in terms of the accuracy and $q$. For the interval use continuous cutoffs and Fejér approximation on the rescaled circle. For a residue exponential $e(jd/q)$ take the nearest cyclic frequency $k/p$ and approximate the remaining bounded-frequency phase in $d/p$ on the interval with the cutoff. The coefficients are uniformly bounded in sum since a fixed finite degree suffices. The resulting error in the average against bounded factors is uniformly small for every centre.

For each resulting frequency $\ell$ and a second function $g=f$ or $g=1_{B_N}$, consider
$$
                  A(x)=E_d e(\ell d/p) f(x+sd)g(x+td).
$$
Fourier expansion gives one term per output frequency $k$. Its two input frequencies $u,v$ satisfy $u+v=k$, $su+tv=-\ell$ modulo $p$. As $k$ varies, each of $u,v$ varies bijectively since $s,t,s-t$ are units. Thus Parseval gives
$$
                 \|A\|_2^2\le \|\widehat f\|_\infty^2\|g\|_2^2\le \delta_N^2 .
$$
By the triangle inequality and Chebyshev the asserted exception count follows, including the linear terms in the expansion of the two indicators. Polynomial approximation is used at a fixed tolerance and costs no accumulating error in the count of exceptional centres.

## Quantitative separation of selected classes

Let $W$ be the preferred child of $P$ and $X$ its other child, classes modulo four. Write $W'$ for the preferred child of $X$ in $L_N$, a class modulo eight. Fix a very small $\kappa>0$ depending only on $c$ and put
$$
               l_N=a_N/2-\kappa,\qquad h_N=1-(1-a_N)/2+\kappa.
$$
The following estimates hold for all sufficiently large triadic windows, after removing at most $O_c(\delta_N^2 N)$ labels in $B_{N/8}$.

* Every $y\in Q$ there has $l_N<r_N(y)<h_N$.
* Every $x\in W\cup W'$ there has $r_N(x)<l_N$ or $r_N(x)>h_N$.

Up to harmless changes at endpoints these give
$$
                  (W\cup W')_L\prec Q\prec(W\cup W')_H \tag{3}
$$
in the inner window, with the displayed quantitative error. Indeed $l_N<a_N<h_N$. The estimates do not require a quantitative rate in the classification.

For the first assertion take a fixed sufficiently deep final leaf $U$ of $P$ in the $L$ order, so its relative size is less than $\kappa/4$. The regular labels of $U_L$ have ranks strictly above $l_N$, those of $U_H$ strictly below $h_N$, by their positions next to $Q$ and the counts in each class. For each centre $y\in Q$, restrict $d$ to $|d|\le N/8$, $y+d\in U$. If $r_N(y)\le l_N$, a pair $y+d\in L_N$, $y+3d\in H_N$ gives an ordered four starting at $y$, provided all three other sites are regular. Indeed $y+2d\in Q$ and $y+3d\in P$. Likewise if $r_N(y)\ge h_N$, the reversed colour assignment gives a decreasing four. Each pair pattern occurs with frequency at least $c^2/2$ by the pair test, outside $O_c(\delta_N^2 N)$ centres. For each centre the three moving sites lose only $o(N)$ choices by injectivity for each site. This is less than the fixed lower bound for sufficiently large $N$.

For the second assertion take $x\in W$ and $d\equiv2\pmod4$, or $x\in W'$ and $d\equiv4\pmod8$, with $|d|\le N/8$. Thus $x-d,x+d$ are in the sibling of the selected class, a subset of $P$. If $l_N\le r_N(x)\le h_N$, all but at most $2\kappa|B_N|+o(N)$ labels of $P$ are on the indicated side of $x$ according to their branch, meaning that those in $L_N$ are earlier and those in $H_N$ later. This follows by (2), allowing the last $\kappa|B_N|+o(N)$ labels in $P_L$ and first such labels in $P_H$ to fail. Let
$$
       u=1_{L_N}(x-d),\qquad v=1_{L_N}(x+d),\qquad w=1_{L_N}(x+2d).
$$
Except for $O(\kappa N)+o(N)$ choices of $d$, if $u\ne v$ then $w=u$. In fact if $(u,v,w)=(1,0,0)$ then $x-d,x,x+d,x+2d$ occur in this order since the selected class in $H_N$ follows its sibling there. If $(u,v,w)=(0,1,1)$ then $x+2d,x+d,x,x-d$ occur in this order since the selected class in $L_N$ precedes its sibling there. These arguments use only regularity of the three moving sites, besides the preceding threshold exceptions. Each moving site is injective in $d$.

For a nonexceptional centre under the pair test, each pair among $u,v,w$ has disagreement frequency within $2\epsilon$ of $2a_N(1-a_N)$. But $\{u\ne v\}$ is contained in $\{w\ne v\}$ up to a relative error $O(\kappa)+o(1)$. Their symmetric difference therefore has frequency $O(\epsilon+\kappa)+o(1)$ and is exactly $\{u\ne w\}$. This is impossible for sufficiently small $\kappa,\epsilon$ depending on $c$. Equivalently, twice the indicator of $u\ne v=w$ equals $1_{u\ne v}+1_{u\ne w}-1_{v\ne w}$. Its expectation under the pair tests is at least $2a_N(1-a_N)-6\epsilon$. The test on the three pairs proves the second assertion, uniformly for all cut densities in $[c,1-c]$.

## Triadic propagation

Choose residues $r_0,r_1$ modulo eight in $W,W'$ respectively. They differ by two modulo four. Choose one fixed integer $b$ with $2b\equiv3r_0-r_1\pmod8$. This implies $b\in Q$ and $2b\equiv3r_1-r_0\pmod8$. Thus each of
$$
                     z_i=3x-2b+8i,\qquad i=0,1,2
$$
takes $x\equiv r_e$ to class $r_{1-e}$ modulo eight. Take $e=j\bmod 2$ for $N=3^j$.

On $|x|\le N/16$ in the selected class, a label regular for (3) at both scales has the same branch assignment in the two windows. Indeed its comparison to any common regular $Q$ label in $B_{N/8}$ decides the branch at both scales. Such labels exist because the two exception counts are $o(N)$. Here regularity refers only to the quantitative separation (3), not to the $o(N)$-error binary classification.

If $x\in L_N$, then $z_i\in L_{3N}$ apart from $O_c((\delta_N^2+\delta_{3N}^2)N)+O_{p,b}(1)$ values of $x$. To prove it, put $b_i=b-4i$ and $y_i=2x-b_i$. All $b_i$ are fixed labels of $Q$. The second constant depends on the listing $p$ and the anchors, through the finite number of predecessors of the anchors. All but finitely many $x$ follow all three $b_i$ in the listing. For large $N$ both $y_i\in Q$ and $z_i$ belong to $B_{3N/8}$. If $z_i$ belonged to $H_{3N}$ we would have
$$
                  b_i\prec x\prec y_i\prec z_i
$$
by the preceding overlap observation and (3) at scale $3N$, a contradiction. Each of $x,y_i,z_i$ is injective in $x$, so the stated exception bound follows. The constant term can depend on the listing and the chosen anchors.

On $[-1/32,1/32]$ let $F_j$ be the indicator which equals $1_{L_N}(x)$ on the cell
$$
                 [(x-b)/N,(x-b+8)/N),\qquad x\equiv r_e\pmod8.
$$
For large $j$ every cell meeting this fixed interval has $|x|\le N/16$. The three corresponding cells of $F_{j+1}$ with labels $z_0,z_1,z_2$ partition this cell exactly, since $z_i-b=3(x-b)+8i$. Consequently
$$
         \big|\{t:F_j(t)=1,\ F_{j+1}(t)=0\}\big|
          \ll_c \delta_N^2+\delta_{3N}^2+1/N.
$$
The right sides are summable under the contradiction hypothesis. Thus almost every point undergoes finitely many downward changes, and its binary values converge. By dominated convergence the limit is an indicator in $L^1$. Yet on any fixed subinterval the average of $F_j$ equals $a_N+o(1)$ by Fourier uniformity on residue classes and intervals. Along a subsequence $a_N$ tends to a number in $[c,1-c]$, so the indicator has this constant average on every subinterval, which is impossible. This proves (1).

## Scope

The proof allows a potentially different minimizing cut at each scale. It uses only absence of fours, plus finiteness of the past of the three ultimate anchors in the last step. The result gives no fixed lower bound on $\beta_N$ and does not settle the existence of a four-free listing. The same proof works in any fixed affine copy using its integer coordinates.

## Supplementary observation about moving anchors

The following independent consequence needs only $\delta_N\to0$. It is unnecessary for (1).

In the order on $B_{3N}$, the empirical distribution of normalized ranks restricted to $B_N$ tends uniformly to the uniform distribution. Indeed at any fixed depth $m$ the two ordered lists of leaves have the same relative masses in $B_N$ and $B_{3N}$ up to $o(1)$ per leaf. A cumulative threshold divides at most one block, of relative mass at most $2^{-m}+o(1)$ in either window. Let $m$ increase. In particular,
$$
                  \sup_{b\in\mathbb Z}|r_N(b)-r_{3N}(b)|=o(1). \tag{4}
$$
The cumulative count for any $b$ gives a threshold even when $b$ is outside both windows.

## Moving a single anchor

There must be arbitrarily large triadic windows with $a_N\le1/2+o(1)$. To see this, start at a growing triadic radius $R$ and choose a regular $b\in Q\cap B_R$. Its rank at $R$ is at least $a_R/2-o(1)$. Increase the radius in triadic steps until $r_N(b)\le a_N/4$ for the first time, which happens because $b$ has a finite past. By (4) and slow variation of $a_N$,
$$
                 r_N(b)=a_N/4+o(1),\qquad |b|=o(N).
$$
Indeed the number of steps needed tends to infinity by the fixed initial gap. Up to $o(N)$ exceptions the labels preceding $b$ are exactly $W\cap L_N$. Both $2b-x$ for $x\in W$ and $3b-2x$ are in $X$ and $Q$, respectively. For $x\in W\cap L_N$ with $|x|\le N/4$, if $2b-x$ is in $L_N$ then
$$
                  x\prec b\prec 2b-x\prec 3b-2x
$$
except for $o(N)$ choices, by (2) and the threshold. Thus all but $o(N)$ such $x$ reflect into $X\cap H_N$. Reflection changes the comparison interval by $o(N)$ labels. Counting the two classes there gives $a_N\le1-a_N+o(1)$.

For completeness the complementary argument gives arbitrarily large triadic windows with $a_N\ge1/2-o(1)$. Start instead with $b$ in the last block of $P_H$ at depth two, and stop at rank $1-3(1-a_N)/4+o(1)$. Let $V$ be the preferred child of $Q$ in $L_N$. Above $b$ one has $P_H$ and $V_H$ up to $o(N)$ exceptions. For $x\in V_H$ with $|x|\le N/4$, its reflection $2b-x$ is in the other child of $Q$ and hence before $b$. Thus $2x-b$ must be in $P_L$, since otherwise $2b-x,b,x,2x-b$ occur in this order. The map $x\mapsto2x-b$ selects one residue class modulo eight and dilates the testing interval by two, preserving the number of candidate labels up to rounding. This gives $1-a_N\le a_N+o(1)$. In particular if $a_N$ converges under these assumptions its only possible limit is $1/2$.
