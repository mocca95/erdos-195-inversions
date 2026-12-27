# A four-free permutation of the naturals that blocks every negative integer

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Write $\mathbb N_0=\{0,1,\ldots\}$. A listing has order type $\omega$. A four is an arithmetic progression in occurrence order with nonzero step of either sign. An extension retains every old comparison. In testing impossibility we allow any total order, even one that places a new label after the entire listing.

**Theorem.** There is a four-free listing of $\mathbb N_0$ to which **no negative integer can be added individually** without a four. In fact, for each finite set $F$ of negative integers, there is a listing depending on $F$ for which exactly those labels can be added. All of $F$ can be added simultaneously in a four-free listing.

For every forbidden $y$ and every positive integer $M$, there are arbitrarily large positive multiples $t$ of $M$ with
$$
 y+9t\ \prec\ y+6t\ \prec\ y+3t\ \prec\
 y+5t\ \prec\ y+10t\ \prec\ y+15t                                      \tag{1}
$$
in the listing of $\mathbb N_0$. Thus the impossibility persists after deleting or arbitrarily relocating any finite set of old labels. One may take infinitely many witnesses with pairwise disjoint sets of six labels in any residue class containing $y$.

Indeed, avoiding the four ending in $y$ with step $-3t$ requires $y\prec y+3t$. Avoiding the four starting at $y$ with step $5t$ requires $y+5t\prec y$. These requirements contradict (1). Disjoint copies follow by successively taking $t$ larger.

The existence of a four-free listing of the naturals was established in work on [problem 196](https://www.erdosproblems.com/196), see [Ho](https://arxiv.org/abs/2609.12780). We use binary orders and saturation as in that work and [Prizmic, Section 5](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf). The device here is to prescribe two groups in a new residue class at each visit and arrange for the next visit to complete (1). The proof is self-contained. A [related obstruction](single.md) concerns particular orders of a set extending unboundedly in both directions. Neither result decides whether some other permutation of the naturals extends to a four-free listing of all integers.

## 1. The setting and invariants

We prove a slightly more general statement. Let $S\subseteq V\subseteq\mathbb Z$ with $V$ bounded below. Suppose that for each $y\notin V$ and each $M\ge1$ there are arbitrarily large positive multiples $t$ of $M$ for which the **six sites** of (1) belong to $S$. We will give a four-free listing of $V$ realizing (1) on $S$ for arbitrarily large such $t$ for each request. Restrict it to $S$. Every subset of $V\setminus S$ is addable simultaneously, and no label outside $V$ is addable. Taking $S=\mathbb N_0$ and $V=S\cup F$ proves the theorem. The hypothesis on $S$ holds, for example, if it has density one in the positive integers. For a fixed $y,M$ and each of the six coefficients $j$, the map $n\mapsto y+jMn$ then misses $S$ on only $o(N)$ integers $1\le n\le N$.

Translate so that $V\subseteq\mathbb N_0$. At each dyadic node (a residue class modulo $2^h$), name its two children modulo $2^{h+1}$ by $B,E$. The $B$ order compares two labels by putting the $B$ child first at the first split, and likewise for $E$. Each is a lexicographic order. The terms of a four alternate children at the node where its step is divisible by $2^h$ but not by $2^{h+1}$. References to a child of a term in the next two assertions concern this node. Maintain the following after each finite stage for every arithmetic progression $a,b,c,d$ of nonzero step in $V$, regardless of occurrence order and whether its entries have yet been listed.

1. If $a,b,c$ have appeared in that order, then $d$ has appeared before $c$.
2. If $a,b$ have appeared in that order and $c,d$ are still absent, then $b$ belongs to $E$.

The assertions hold initially. Choices are permanent where fixed. We fix only finitely many nodes in each stage.

## 2. A stage

Schedule every pair $(y,M)$ with $y\notin V$ and $M\ge1$ infinitely often. For the current pair let $U$ be the greatest label already listed, or zero at the start. Take a power $q=2^h>3U+|y|+1$ with $h$ strictly greater than all previously fixed depths. Fix any missing choices above depth $h$, meaning depths less than $h$. Each leaf modulo $q$ contains at most one old label.

Assign positive cutoffs to the leaves in $B$ order, taking the first above $3U$ and the stage number, and each next more than three times the previous. Include all still unlisted members of $V$ up to the cutoff in each leaf. **List** the new labels by leaves in the reverse order, namely $E$ order. At every node above the leaves, for each new $w$ in $B$, all members of $V$ in $E$ up to $2w$ have been listed by the end of the stage. This follows from the cutoff order. All labels are eventually listed by the lower bound on the first cutoff.

In an ordinary leaf order the entire set through its cutoff by $B$, fixing choices at nodes separating these labels so that the unique old label, if any, comes first. This is possible by following the path of that label. Append only the new labels.

In the special leaf $y+q\mathbb Z$ the sites in $V$ are among
$$
                         y+qj,\qquad j\ge1.
$$
Indeed $y$ is missing, $y-q<0$, and $y+q>U$. In particular this leaf is new. Choose $t=qu$ giving all six sites in $S$, with $M\mid t$ and $t$ as large as needed. This is possible by the hypothesis with $qM$. In the local coordinate
$$
                        n=j-5u
$$
the ray starts at $-A$ with $A=5u-1$. Use precisely the cutoff $y+q(10u-1)$, corresponding to $n=A$, choosing $t$ large enough to meet the preceding cutoff constraints and exceed the stage number. In this leaf order the available sites of $[1,A]$ by $B$, then those of $[-A,0]$ by $E$. These are intervals of the coordinate $n$. Choose $B$ towards $n=0$ at every node on its path used for these comparisons. In particular fix this choice in the classes $0$ modulo $l$ and $2l$ in the local coordinate, where $l$ is the greatest power of two dividing $u$. Elsewhere choose freely. The local dyadic tree is exactly the subtree in this leaf, since differences are scaled by $q$. All choices needed are at finitely many nodes.

## 3. Checking the invariants

For a four splitting above the leaves, first consider assertion 1 with $c$ new. If $d$ is old there is nothing to prove. Otherwise $b$ belongs to $E$, by the previous assertion 2 when $b$ is old and by the order of the new leaves when $b$ is new. Hence $c$ belongs to $B$ and $d$ to $E$. As $d=2c-b\le2c$, saturation includes $d$ and the leaf order puts it before $c$. For assertion 2 with $b$ new, if $b$ were in $B$, then $c$ would be in $E$ with $c=2b-a\le2b$, hence listed. Old conclusions persist.

For a four contained in one ordinary leaf the listed labels there have the $B$ order, old label included. No three alternating terms are in order, and any ordered initial pair ends in $E$.

For a four in the special leaf use local coordinates throughout. All available values from $-A$ through $A$ have been listed. An ordered triple cannot stay in either group by alternation. Thus $a>0$, $c\le0$, and $d<c$ is also in the second group since $d\ge-A$. If $b$ was in the first group then $a\prec b$ puts $b$ in $E$. If in the second then $b\prec c$ puts $b$ in $E$ as well. Hence $d$ belongs to $E$ and precedes $c$ in the second group. For assertion 2, if $c,d$ remain absent, $c>A$ and $b=(a+c)/2>0$. Both $a,b$ must have appeared in the first group, giving $b\in E$.

This proves both assertions and therefore avoidance at every stage.

## 4. Checking the witness

In local coordinates the six sites have values
$$
                           4u,\ u,\ -2u,\ 0,\ 5u,\ 10u .
$$
The first two lie in $[1,A]$ and split at the multiples of $l$, with $4u$ in the child of zero. The next two lie in $[-A,0]$ and split at the multiples of $2l$, with $-2u$ outside the child of zero. Thus both pairs occur in the claimed order, the first pair before the second.

The last two exceed the special cutoff. They are listed at the very next stage since its minimum cutoff exceeds three times the previous maximum, which is at least $y+9t$, and $3(y+9t)-(y+15t)=2(y+6t)>0$ since $t\ge q>|y|$. At their split, the multiples of $l$ in local coordinates, $5u$ is outside the child of zero and $10u$ is inside. The new partition separates the two children by the depth requirement. Its $E$ order gives the last comparison of (1). This proves the theorem.

[Finite checks](ray_checks.py) test the two groups, both invariants, the following visit and the disjoint obstructions. [Output](ray_checks.txt). These computations are separate from the proof.
