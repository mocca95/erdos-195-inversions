# Arbitrary reinsertion of the deleted negatives

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Use [the listing construction](README.md), with either its ordinary reserve or the enlarged one in [the rearrangement note](repair.md). The set $D$ contains the last two terms of every ordered four. Delete it and keep the order of its complement. Can we insert its members anywhere, changing even their positions relative to arbitrarily distant labels, and obtain an order avoiding four?

**Theorem.** Every total order of $\mathbb Z$ extending this particular order of $\mathbb Z\setminus D$ contains an ordered four. In fact in every residue class modulo every positive integer any set meeting the ordered fours within that class has divergent reciprocal sum of the absolute values of its nonzero members. This last assertion counts both signs. The theorem holds for any choice of designated children in the construction.

**Corollary.** Let $V$ be any set of integers carrying a four-free total order. Suppose that outside a set $H$ its order agrees with the given one on the common labels $V\setminus(D\cup H)$. For every residue class $A$,
$$
        \sum_{\substack{n\in A\cap((\mathbb Z\setminus V)\cup H)\\ n\ne0}}
                     \frac1{|n|}=\infty .
$$
Thus filling even part of the holes while leaving only a summable set missing requires changing comparisons among the other labels. The restriction to this particular order matters.

The same theorem and corollary apply to the explicit density-one construction of [Prizmic](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf) with the cutoffs of his Section 5.1. See Section 4 below.

The new freedom here is arbitrary placement of $D$. In [the other obstruction](repair.md) one can move a larger set of labels but only within the original positions of each component. Neither result rules out changing further comparisons to construct a different listing.

## 1. A finite obstruction

For integer coordinates $n$ compare binary digits starting at the least significant digit, using the residues modulo powers of two also for negative integers. Write $B$ for the order that puts bit one before bit zero at the first difference, and $E$ for its reverse.

Use the following four sets of indices inside $[-312,228]$.
$$
\begin{aligned}
 P&=\{2,6,11,12,16,18,19,20\},\\
 G&=\{-7,-6,-4,-2\},\\
 X&=\{-312,-244,-204,-196,-164,-140,-110\},\\
 Y&=\{24,28,36,44,50,52,56,58,76,79,86,94,95,120,156,228\}.
\end{aligned}
$$
Suppose $P\prec G\prec Y$. On $P,X$ assume order $B$, and on $G,Y$ order $E$. There is **no** condition on where $X$ occurs relative to the other three sets. Then the interval contains an ordered four. In fact only the within-set comparisons used below are needed.

Suppose otherwise. Each row gives four sites in arithmetic progression with the last column specifying a forced comparison. In a row marked $i$, the other two adjacent comparisons already point forward, so comparison $i$ (numbered from one) must point backward. Use transitivity between rows.

| Row | Progression in the direction tested | $i$ | Forced comparison |
|---|---|---|---|
| 1 | $11,2,-7,-16$ | 3 | $-16\prec-7$ |
| 2 | $-50,-7,36,79$ | 1 | $-7\prec-50$ |
| 3 | $-16,18,52,86$ | 1 | $18\prec-16$ |
| 4 | $18,-16,-50,-84$ | 3 | $-84\prec-50$ |
| 5 | $-28,-2,24,50$ | 1 | $-2\prec-28$ |
| 6 | $16,-6,-28,-50$ | 3 | $-50\prec-28$ |
| 7 | $-196,-140,-84,-28$ | 2 | $-84\prec-140$ |
| 8 | $-96,12,120,228$ | 1 | $12\prec-96$ |
| 9 | $12,-96,-204,-312$ | 2 | $-204\prec-96$ |
| 10 | $19,6,-7,-20$ | 3 | $-20\prec-7$ |
| 11 | $-58,-7,44,95$ | 1 | $-7\prec-58$ |
| 12 | $-20,18,56,94$ | 1 | $18\prec-20$ |
| 13 | $18,-20,-58,-96$ | 3 | $-96\prec-58$ |
| 14 | $-32,-2,28,58$ | 1 | $-2\prec-32$ |
| 15 | $20,-6,-32,-58$ | 3 | $-58\prec-32$ |
| 16 | $-84,-4,76,156$ | 1 | $-4\prec-84$ |
| 17 | $-4,-84,-164,-244$ | 2 | $-164\prec-84$ |
| 18 | $-110,-84,-58,-32$ | 2 | $-58\prec-84$ |

In rows 6 and 15 use $-6\prec-2$ in $G$. In row 7 use rows 4 and 6. In row 18 use $-110\prec-164$ and row 17. The resulting cycle is
$$
     -84\prec-140\prec-204\prec-96\prec-58\prec-84 ,
$$
using rows 7, 9, 13, 18 and $-140\prec-204$ in $X$.

For use with arbitrary binary preferences we list the splits needed for the within-set comparisons. A split $(m,r)$ means that the two indices agree at $r\bmod m$ and differ modulo $2m$.
$$
        (1,0),\quad (2,0),\quad (4,0),\quad (4,2),\quad
        (8,4),\quad (16,12),\quad (64,52).                                  \tag{1}
$$
For instance the comparisons in $X$ are $-196\prec-140$, $-140\prec-204$, $-204\prec-312$, $-110\prec-164$ and $-164\prec-244$. Their respective splitting moduli are $8,64,4,2,16$.

## 2. Placing the indices in a fresh leaf

Let $C$ be a positive fresh leaf of modulus $q$ and cutoff $K$. Write $C=r_0+q\mathbb Z$ with $0\le r_0<q$. Omit the last leaf of each positive stage. The weight $\sum 1/q$ omitted is at most $\sum_s 2^{-s}$ by the minimum depths. Thus we can assume there is another leaf later in cutoff order in this stage. All cutoffs of later stages are then at least $32^2K$. For the moment take $K/q\ge2^{24}$. All splits in $C$ with child modulus at most $128q$ separate members of the original $W=C\cap[-5K,K]$ and have fixed preferences. They are interior nodes in the next two partitions. In the coordinate $z$ with label $r_0+qz$ the negative preference $B$ can be different at each node.

Use labels
$$
    \phi(n)=x+tn,\qquad x=r_0+qz,\quad t=qv,\quad v\ \text{odd},
    \qquad 0<x<K/1000,\qquad 0.047K<t<0.0474K .
$$
Then the images of $P$ are in $[0,K]$, those of $G$ are in $[-K/3,0)$, those of $X$ in $[-40K,-5K)$ and those of $Y$ in $(K,40K]$. All four prescribed sets are outside $D$. No earlier reserved set meets $C$, the current leaf deletes only in $[-5K,-K/3)$ and the first possible magnitude deleted in any later stage exceeds $32^2K/3$. The groups occur in order $P,G,X,Y$ in the listing. The $P$ sites are in the creating visit, $G,X$ in the two groups of the next visit, and $Y$ in the following positive visit. At the required nodes $P,X$ follow the negative preferences and $G,Y$ the positive ones. Every index used in the table has image in
$$
          C\cap\{w:0.093K<|w|<15K\}.
$$
These local sets are disjoint across leaves of the same stage by residues and across the retained positive stages by the factor $32^2$.

For each required split $(m,r)$ we want the child containing $z+v(r+m)$ to be the negative preference, where the parent is the class of $z+vr$ modulo $m$. This ensures that index bit one comes first for the negative preference and last for the positive one. At fixed $m$ the child test uses the next bit of $z+vr$, since $v$ is odd.

These tests can be imposed simultaneously. Start with $v=1$. At $m=1,2,4$ successively choose $z$ modulo $2m$ to satisfy the test for $r=0$, keeping its previously chosen residue modulo $m$. At $m=4$, replacing $v$ by $v+2$ flips the test at $r=2$ because $z+2v$ changes by four, and preserves all the $r=0$ tests. Do so if needed. Keep this $v$ and choose the next bits of $z$ for $m=8,16,64$. At each step there is only one test and adding $m$ flips the child without changing its parent. The unused bit at $m=32$ may be arbitrary. The resulting congruences on $z,v$ modulo $128$ suffice. Only comparisons at the listed splits are imposed by this argument.

For the specified intervals of $x,t$ each of the two progressions of possible parameter values has spacing $128q$, giving a positive constant times $(K/q)^2$ admissible maps. For example $K/q\ge2^{24}$ makes each interval longer than twice this spacing. The table therefore applies **regardless of the placement of the other indices**, including those mapping into $D$.

## 3. Multiplicity and the cost of hitting the fours

More generally fix one class $A$ modulo $2^\ell u$, where $u$ is odd. Take the positive fresh leaves $C$ retained in Section 2 of depth at least $\ell$ within its prescribed dyadic class. In addition require $x\in A$ and $t\equiv0\bmod u$. Since $q$ is a power of two and $v$ is odd, $t$ already vanishes modulo $2^\ell$. The Chinese remainder theorem changes the spacing for both parameter intervals to $128qu$. Discard the leaves with $K/q<2^{24}u$. Their total weight $\sum 1/q$ is bounded above by $2^{24}u\sum_j 1/K_j<\infty$, since the cutoffs grow geometrically. On every remaining leaf there are at least $c(K/(qu))^2$ choices for an absolute $c>0$.

For each choice one of the eighteen rows must be in occurrence order. Two distinct images in a specified row determine $x,t$. Thus at least $c(K/(qu))^2/18$ distinct fours in this local set inside $A$ occur. Even if the order has been changed further, the number of ordered fours there plus the number of inverted pairs among the original labels outside $D$ there is at least $c'(K/(qu))^2$ for another absolute $c'>0$. Indeed each map now supplies a four or a violation of one of finitely many comparisons on the fixed sets of Section 1. The same two-site multiplicity bound applies to each comparison.

For disjointness fix just one available $t$ in each leaf. We have at least $K/(256000qu)$ choices for $x$, since the interval for $x$ has length $K/1000$ and the spacing is $128qu$. If $x+tn=x'+tn'$ then $|x-x'|<K/1000<t$ forces $x=x'$ and $n=n'$. Hence the images of the entire table for different $x$ are disjoint. They remain disjoint across leaves and stages by the disjointness of the local sets and avoid zero since $0<x<t$.

In the reinsertion problem each copy gives a four, so a hitting set pays at least $1/(40K)$ per copy in reciprocal sum. The sum of $1/q$ over the leaves in question diverges by the positive-stage weight argument in Section 5 of [the construction](README.md) and the finite weight discarded above. This proves the theorem. For the corollary, each copy must either have a label missing from $V$ or have an image of a prescribed label in $H$. Otherwise all the required comparisons hold and the rows force a four in $V$. The identical estimate proves divergence.

## 4. The explicit density-one construction of Prizmic

Take [Prizmic's manuscript of 22 December 2026](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf), specifically the choices in the proof of Theorem 1 from Theorem 21 in Section 5.1, used at every stage in Section 5.3 with Table 2. Denote the missing negatives by $D$ in this application. The conclusion concerns **these orders**, with all the free child choices allowed there. It makes no claim about every order of the same density-one set, about his Lean implementation, or about all uses of his general criterion.

Here the only missing labels are negative and their magnitudes are confined to the union of $(100^j,4\cdot100^j]$. In a positive stage the classes $C$ have modulus $q=2^n$ and cutoffs $K=100^J$ with
$$
            J=4^n+(i-1)q+r_0,\qquad C=r_0+q\mathbb Z,\quad
            0\le r_0<q,\quad 1\le i\le q.
$$
The integer $n$ is at least the preceding maximum magnitude plus the stage number. In particular $K/q$ tends uniformly to infinity. The maximum magnitude after the stage is at least $K-q$ for each of its classes since all nonnegatives through the class cutoff there are present. The next stage therefore has least cutoff exceeding $1000K$ for all sufficiently late stages, by the explicit prescription. The following positive stage does too.

Use the same parameters $x,t$ in each of these classes. All four prescribed sets are present. In particular the $G$ magnitudes lie between $0.093K$ and $K/3$, strictly above $4K/100$ and below $K$. The $X$ magnitudes are strictly above $5K$ and below $15K$, away from both the window at $K$ and the one at $100K$. None of these labels was listed before the creating positive stage since their magnitudes exceed the previous maximum.

In Table 2 of that paper the first child in this positive visit within a class of level $n$ is called $e(h)$, and $E(h)$ becomes its sibling. Thus $e(h)$ is the subsequent negative preference. All splits we use are retained permanently since both children contain listed nonnegatives through $K$ at this stage. In particular these nodes are below the new bound on split levels. The following negative visit has the $G$ images in the first group of this class with preference $E(h)$ and the $X$ images in the second group with preference $e(h)$. In the subsequent positive visit the $Y$ images follow $E(h)$. This gives exactly the comparisons in Section 2, using its construction of $z,v$ for these choices. It uses no prior comparison between any of the unprescribed sites.

The local sets are disjoint by residues inside a stage and by magnitude across stages. For each fixed $\ell$ and every sufficiently late positive stage the classes inside a prescribed dyadic class modulo $2^\ell$ have total weight $2^{-\ell}$. Sections 1–3 now prove the theorem and corollary for this order as well.

In this application there is also a [two-progression obstruction](single.md) which forces a four even when just one of many possible labels is restored.

A general listing need not contain the four prescribed groups of labels with these comparisons.

[The check](relocation_checks.py) verifies the table by transitivity and exclusion of fours and checks the split list and the choice of parameters on all 128 sequences of answers to the seven adaptive tests. See [the output](relocation_checks.txt). The proof itself requires only the displayed comparisons and arithmetic.
