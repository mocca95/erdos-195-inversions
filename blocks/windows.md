# How long can the intact intervals be?

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

For a set $V$ containing all of $\mathbb N_0$ let $D=\mathbb Z\setminus V$. Write $L_V(u,\lambda)$ for the greatest number of consecutive integers $n$ in $(u,\lambda u]$ with $-n\in V$. A listing has order type $\omega$. A four is an arithmetic progression in occurrence order with nonzero step of either sign.

**Theorem.** Suppose $g(n)>0$ is nondecreasing and unbounded, $n/g(n)$ is nondecreasing and $\sum 1/(ng(n))$ diverges. Prescribe any positive function $h(n)=o(n)$. There is a set $\mathbb N_0\subseteq V\subseteq\mathbb Z$ and a four-free listing of $V$ with the following properties.

* The missing labels form an infinite set of negative integers. Uniformly over intervals $I$ of $n$ consecutive integers,
$$
                        |D\cap I|=o(n/g(n)).
$$
* For every fixed $\lambda>5/4$,
$$
                   L_V(u,\lambda)/h(\lfloor u\rfloor)\longrightarrow\infty .
$$
For every fixed $\lambda>1$ one has $L_V(u,\lambda)/g(\lfloor u\rfloor)\to\infty$.
* Every single missing integer creates a four wherever it is inserted, even in the restriction of this order to the nonnegative integers.

One can take, for instance, $h(n)=n/\log(n+2)$. The same listing works for all the indicated $\lambda$. At $\lambda=5/4$ no construction by the ordinary visits below can guarantee even $L_V(u,\lambda)\ge\sqrt u$ for all sufficiently large $u$. Section 4 gives a sharp series condition at this endpoint for positive nondecreasing sublinear functions within the method. We have no such obstruction for unrestricted listings.

[Prizmic](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf) gives a four-free listing on a density-one set by deleting negatives in residue classes. The present construction uses his two groups, via [the variable-depth construction](README.md) and [the maximality argument](maximal.md). Instead of a whole missing window in a class we keep a number of intervals inside it. In Section 5 we check explicitly why the resulting example is not covered by the hypotheses of his Theorem 6.

## 1. A finite set of intervals

Fix $\rho>5/4$. We construct an open $U\subset(0,\infty)$ containing $(0,\epsilon)$ and $(5,\infty)$ for some $0<\epsilon<1/10$. Every interval $(v,\rho v)$ contains an open subinterval of $U$. The property we need is this.

There is no real arithmetic progression $a,b,-s,-t$ with $|a|,|b|\le1$, $t>1$, $s,t\in U$ and $-b\in U$ if $b<0$.

Indeed $s=(2t-a)/3>1/3$ and $t=2a-3b\le5$. If $b\ge0$, then
$$
          1<t\le2,\qquad (2t-1)/3\le s\le t/2 .
$$
Choose just three centers for $U$ in $(1,2]$, at $5/4,3/2,9/5$. The corresponding intervals to avoid for $s$ are
$$
        [1/2,5/8],\qquad [2/3,3/4],\qquad [13/15,9/10].
$$
The largest endpoint ratio is $5/4$. We can choose a finite list of centers in $(0,1)$, avoiding these closed intervals, starting below $1/3$ and ending close enough to 1 that the ratio to $5/4$ is less than $\rho$. Make every successive ratio less than $\rho$ by placing centers close to the two sides of each gap and subdividing the remaining intervals geometrically. Continue after $9/5$ with centers in $(2,5)$ until the ratio to 5 is also less than $\rho$. At this point no pair of centers can realize the inequalities for $s,t$.

If $b<0$, write $x=-b$, so
$$
                      0<x\le1,\quad 2s=x+t,\quad s>1/2.
$$
Perturb the finite list of centers slightly, preserving all the strict separations already obtained, avoiding $1/2,1,2,5$, and avoiding the finitely many equations $2s=t$ and $2s=x+t$ among the relevant centers. These are proper hyperplanes even if the same center is used for $x,s$ or $s,t$, since $x\le1<t$. Take $\epsilon$ less than half the smallest center and less than half every relevant $|2s-t|$. Add sufficiently many centers below the smallest center to bring all ratios from $\epsilon$ up to that center below $\rho$. Avoid the finitely many values $2s-t$ when adding them. These new centers cannot be $s$ or $t$. Now thicken all centers to sufficiently short open intervals. By the strict inequalities and finiteness the exclusions still hold, including for $0<x<\epsilon$. This proves the claimed property of $U$.

We may use a constant $\delta>0$ depending on this choice of $U,\rho$ such that $(v,\rho v)\cap U$ contains an interval of length $\delta v$ for every $v>0$. On a compact range of positive $v$ this follows by taking a smaller interval at each point and using a finite subcover. Outside a compact range the assertion follows from the two open ends of $U$.

## 2. Stages and visits

Use the construction of [the maximal listing, Sections 1–2](maximal.md) with no prescribed missing set. We specify the modifications, including the budget for the changing scales in Section 3. As there, begin with $-1$ missing, reserve only retained labels, and process ordinary fresh leaves, isolated leaves and one requested special leaf in each positive stage. At each stage $j$ choose
$$
                \rho_j=5/4+1/(8j)
$$
and let $U_j,\epsilon_j,\delta_j$ be given by Section 1. In every **ordinary fresh** leaf $C$ of either sign, of cutoff $K$, declare missing precisely the negatives in that leaf with $|x|/K\notin U_j$, keeping all earlier declarations in force. The new declarations are confined to $[\epsilon_jK,5K]$ in magnitude. We separate these ranges from all earlier cutoffs and reservations. For an isolated leaf make no declarations.

To verify avoidance, use [Section 3 of the construction](README.md#3-verification-at-one-node). Its only possible exception in an ordinary fresh leaf would have
$$
                    |a|,|b|\le K,\qquad -5K\le d<-K
$$
for an arithmetic progression of retained labels $a,b,c,d$ in this leaf. Then $c<0$ and after division by $K$ these labels contradict Section 1. All comparisons and saturation estimates in the ordinary visits remain valid.

Here is a version of the special visit which makes **no further deletions**. Request each already missing negative $y$ infinitely often as in [the maximality proof](maximal.md). At its turn in the traversal descend along $y$ to a modulus $q>2|y|$ as large as necessary, making this path first for assigning cutoffs. The leaf is disjoint from the reserve. Put $K=y+4q$, and in coordinates $x=y+qk$ append the four available nonnegative labels in index order
$$
                             3,\ 2,\ 1,\ 4 .
$$
Choose the positive preference $E$ toward the even indices, toward $0\bmod4$ in the evens, toward $0\bmod8$ in the multiples of four, and toward $3\bmod4$ in the odds. Reserve also indices $8,12$. Do not introduce a first negative group for this special leaf.

We check the two assertions of [the maximality proof](maximal.md#2-avoidance-and-the-six-comparisons) immediately after this visit, for progressions inside the special leaf. The only ordered arithmetic triple is $3,2,1$ and it points to the missing index zero. For pairs whose two continuations are absent and of one sign, the possible pairs with positive continuations are $(3,4),(2,4),(1,4)$, all ending in $E$. The only pair with two negative continuations in the domain is potentially $(3,1)$, ending in $B$ at the split of the odds. The remaining pairs require the missing zero. This uses actual labels for signs, so indices at least one are positive and those at most zero negative. The ordinary induction therefore applies from the next interior visit. All cuts of the next positive stage exceed $5K$, so indices 8 and 12 occur there in this order at their already fixed split. Inserting $y$ would require it before index 1 and after index 4 to avoid the two progressions on indices $(3,2,1,0)$ and $(0,4,8,12)$. Thus it is impossible.

## 3. Spacing the cutoffs

Put $F(n)=n/g(n)$. This tends to infinity by the series hypothesis. At a fixed stage $j$ we need an unlimited supply of cutoffs $K$, separated by a factor $A_j>100j/\epsilon_j$, with $F$ at least doubling and with $\sum 1/g(K)$ divergent. Use integer powers of an integer $A_j$ and select by successive doublings of $F$, just as in [Section 1 of the construction](README.md#1-choosing-variable-depths). For clarity the series on powers diverges by grouping, and after a selected power $K$ the contribution up to but excluding the next selection is at most
$$
                       \frac{2}{g(K)}\sum_{i\ge0} A_j^{-i}.
$$
Any tail suffices. For each ordinary fresh leaf of modulus $q$ require
$$
                            1/q\le1/(128j\,g(K)).
$$
The dyadic subdivision rule in that section partitions any available subtree in finite time, since the offered lengths have divergent sum and are nonincreasing within the stage. Process isolated leaves and the special leaf in traversal order as in [the maximal construction](maximal.md), skipping ahead as necessary when returning to the supply. Take all consecutive actual cutoffs, including special or isolated ones, sufficiently separated that for each new ordinary cutoff in stage $j$, $\epsilon_j K$ exceeds 100 times the preceding cutoff and all earlier reserved magnitudes. Require at least a factor 32 and doubling of $F$ throughout, and the original stage lower bounds. All are finite requirements when choosing the initial supply or restarting after a special or isolated leaf. Initial depths are as in the original construction, in particular at least $j$ and with $|R|2^{-L}\le2^{-j}$ for the reserve before the stage.

An ordinary cutoff contributes at most $5F(K)/(128j)+1$ missing labels. Those with $K\le n$ contribute $o(F(n))$ by doubling, since the first finitely many stages give a finite set and there are $O(\log(2+F(n)))$ contributing cutoffs. An interval of length $n$ meets the declaration ranges of at most one larger cutoff, by separation. That cutoff contributes at most $1+n/(128j g(n))$, which is $o(F(n))$ since its stage tends to infinity. This also proves $L_V(u,\lambda)/g(\lfloor u\rfloor)\to\infty$ for fixed $\lambda>1$, by dividing the available length among the runs between missing sites, using $F(n)=O_\lambda(F(\lfloor u\rfloor))$ for $n$ comparable to $u$.

For the stronger assertion, use the fact that $\epsilon_jK$ exceeds $100j$ times the previous cutoff. Impose this also when restarting the supply between stages or after isolated or special leaves. Take the supplies so late that
$$
      h(\lfloor v\rfloor)\le \delta_j v/j
      \qquad\text{for all }v\ge \epsilon_j K/j
$$
at each ordinary cutoff. This is possible since $h(n)=o(n)$. Fix $\lambda>5/4$. For large $u$ at most one declaration range meets $(u,\lambda u]$. If it meets a range of stage $j$, then $j\to\infty$, $\lambda>\rho_j$ and $u\ge\epsilon_j K/j$ eventually. By scaling Section 1 there is an interval of length $\delta_j u$ inside $(u,\lambda u]$ with **all** its integer magnitudes retained. The bound just imposed, and the fact we can decrease $\delta_j$ and increase $K$ to require $\delta_j\epsilon_j K/j\to\infty$, give the asserted ratio even after rounding. If no range is met, the whole interval is available.

## 4. Necessity of a gap in one child

This part applies to any four-free listing by these visits with all nonnegatives present, regardless of how the missing set was chosen. In an ordinary fresh positive leaf with cutoff $K$, modulus $q$, let $B$ be the child first in the creating visit and $E$ the other. The next negative visit places all available magnitudes up to $K$ in this leaf before the remaining ones. Either

* all negative labels in $E$ with magnitudes in $(K,5K/4]$ are missing, or
* for some $t\in(K,5K/4]$ all negative labels in $B$ with magnitudes in
$$
                         ((2t-K)/3,\ t/2]
$$
are missing.

Otherwise choose an available $-t$ in $E$ and an available $-s$ in $B$ in the indicated intervals. Then $a=2t-3s$ and $b=t-2s$ satisfy $0\le b<a\le K$. They share children with $-s,-t$ respectively by alternation. Thus $a,b,-s,-t$ occur in this order, a contradiction. Both intervals have endpoint ratio at least $5/4$. In particular for some $K/3\le u\le K$ every label of one child in this negative window $(u,5u/4]$ in magnitudes is missing, giving
$$
                          L_V(u,5/4)<2q .
$$

For comparison [Prizmic, Proposition 32](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf#page=18) proves a deletion bound under related assumptions involving future comparisons. His [Corollary 33](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf#page=19) proves harmonic divergence under his Theorem 6 by a separate argument. Here the two groups give a whole gap in one child.

The ordinary fresh positive leaves have divergent sum of $1/q$. Indeed at each positive stage the classes meeting the reserve have total weight at most $2^{-j}$, and the requested class has weight at most $2^{-j}$, leaving the rest for ordinary fresh leaves. The same argument in a fixed class modulo $2^\ell$ leaves at least $2^{-\ell}-2^{1-j}$. Thus $D$ is infinite. In fact in each fixed residue class modulo $2^\ell m$ with $m$ odd the reciprocal sum of the missing magnitudes diverges. In each compatible leaf of depth at least $\ell$, the gap contains at least $K/(24qm)-1$ such magnitudes by the Chinese remainder theorem. The windows of magnitudes are disjoint by cutoff separation, and the errors $O(1/K)$ are summable.

If $g_0$ is positive nondecreasing and $\sum 1/(n g_0(n))<\infty$, no such listing can have $L_V(u,5/4)\ge g_0(\lfloor u\rfloor)$ for all sufficiently large $u$. Otherwise $2q> g_0(\lfloor K/3\rfloor)$ on every late ordinary fresh positive leaf. The reciprocal of the right side is summable along geometrically separated cutoffs by grouping the series, contrary to divergence of $\sum 1/q$. This gives the stated endpoint obstruction, including $g_0(n)=\sqrt n$.

**The endpoint for lengths alone.** For any positive nondecreasing $g_0$, the conclusion $L_V(u,5/4)/g_0(\lfloor u\rfloor)\to\infty$ is possible in this method exactly when $g_0(n)=o(n)$ and $\sum 1/(ng_0(n))$ diverges. Necessity follows from the preceding paragraph and the trivial length bound. For sufficiency, when the specific uniform bound on the number of deletions is not requested, take **all** successive powers in each supply, omitting the doubling requirement on $F$. Require
$$
                      1/q\le1/(128j\max(1,g_0(5K))).
$$
The sum of these offers still diverges at every fixed stage by grouping into intervals between the successive $5K$. The ordinary ranges meeting any fixed multiplicative window at large $u$ number at most one. Inside it, all missing labels lie in one class of modulus $q\ge128j g_0(\lfloor u\rfloor)$, since $5K\ge u$. The longest intact run for each fixed $\lambda>1$ has length at least a constant depending on $\lambda$ times $\min(u,q)$ for large $u$. This proves sufficiency since $j\to\infty$ and $g_0(n)=o(n)$. Density one still follows, for instance by counting $o(u)$ omissions on $(u,2u]$ and summing dyadic intervals.

## 5. Relation to the earlier criteria

For this $V$, no fixed dyadic ball is a base ball in [Prizmic, Proposition 31](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf#page=18), since the negative magnitudes have density one. Nor can $V$ in any fixed ball satisfy his condition (H) of Theorem 21. For modulus $2^n$ the last row of the required table would need cutoffs $K\ge3^{2^n-1}$. The intact intervals with $\lambda=4$ and, for example, the additional requirement $h(n)\ge\sqrt n$ give a subinterval in $(K,4K]$ longer than $2^n$ for every sufficiently large such $K$. This meets every class modulo $2^n$, including a class inside the fixed ball. We can always impose this extra requirement by replacing $h$ at the outset by $\max(h,\sqrt n)$. The mirror of the restriction fails (H) as well, since it contains every negative of a fixed class. This excludes the alternatives of his Theorem 6. The conclusion concerns those sufficient conditions only.

[Finite tests](windows_checks.py) check sample templates, the special visit and the gap argument. [Output](windows_checks.txt).
