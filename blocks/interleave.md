# A local obstruction to repairing a positive visit

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

This concerns the transient stage of a construction, not a restriction
on the entire future order. The order inside each visit can be arbitrary.
Intervals below contain integer labels. Write $-I=\{-i:i\in I\}$.
For integers $s\ge32$, $K\ge100s$, define
$$
\begin{aligned}
 P&=[0,s]\cup[K/2,K/2+9s]\cup[K-3s,K],\\
 N&=-([2s,9s]\cup[K/2,K/2+8s]\cup[K+5s,K+16s]),\\
 I&=(K,K+18s],\\
 J&=[3K/2,3K/2+26s]\cup[2K,2K+10s]\cup[5K/2,5K/2+26s].
\end{aligned}
$$
In a total order of $[-3K,3K]$ suppose $P$ precedes $N$ and $N$
precedes $I\cup J$. Choose any cut after $N$ and before $I\cup J$.
A demand is an arithmetic progression $a,b,c,d$ with $a\prec b$
both before the cut and $c\in I,d\in J$. In the absence of an ordered
four the demand forces $d\prec c$. Label the demand by the node where
$c,d$ split and the child there containing $d$. We shall use just the
root and the two parity nodes. Since $d$ and $b$ lie in the same child,
a positive-demand rule at a node assigns one child and requires every
such demand at that node to be labelled by the assigned child.

**Proposition.** Either the order has at least $10^{-7}s^2$ ordered fours,
or in one of those three nodes **each** child labels at least
$10^{-7}s^2$ distinct demands. In particular, in a four-free order every attempt to restore
the positive-demand rule at both depths after visiting the negative
blocks fails, even with arbitrary interleaving within the two visits.
No condition is imposed on the order of the negative labels outside
$N$. There is no assumption of a binary order on the remaining labels.

The setting is related to
[the three-block argument of A. Ledesma Márquez](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/CornerFrame.lean)
and [its quantitative form](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/CornerMass.lean).
See also [ArmFrame](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/ArmFrame.lean) and [ArmMass](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/ArmMass.lean) for the case of an unconstrained outer negative interval, and [Forks](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/Forks.lean) for persistent conflicts at the root or a child across cuts of a listing.
Here one can leave all the gaps between the indicated short intervals
unconstrained. The conclusion counts both directions of demands while
keeping the first target near $K$ and the second in three short bands.
It does not force any particular comparison among the targets beyond
the individual demands.

**Proof.** At each node call a child preferred if it labels at least as
many demands as the other child, breaking ties arbitrarily. Write $A$
for the preferred parity and $B$ for the other. Write $V$ for the
nonpreferred child of $B$, a residue modulo four. All congruence
conditions below refer to the displayed signed integers.

Take $u\in[2s,3s]$ with $-u\in V$ and $h\in[s,2s]$ divisible by four.
If $-u,-(u+h),-(u+2h),-(u+3h)$ appear in that order, record a four.
Otherwise take the first $i\in\{0,1,2\}$ such that, setting
$y=u+ih$ and $Y=y+h$, we have $-Y\prec-y$.

Choose $r\in[s,3s/2]$ so that $x=K+2y+r$ satisfies $-x\in A$.
Choose $b\in[0,s/2]$ so that $t=(x-b)/2$ is integral and $-t\in V$.
Put $R=2b+t$ and $w=2x-Y$. The labels
$x-2Y=K+r-2h,b,R$ belong to $P$, and $-Y,-y,-x,-t$ belong to $N$.
Also $w\le 2K+23s$, so $-w$ is available regardless of its position.

Stop as soon as a four or a demand is recorded.

* If $-x\prec-y$, record the demand
  $(-x,-y,x-2y,2x-3y)$. It labels the nonpreferred parity $B$.
* Otherwise $-Y\prec-y\prec-x$. The progression
  $(x-2Y,-Y,-x,-w)$ either gives a four or forces $-w\prec-x$.
* If $b\prec R$, record the demand
  $(b,R,2R-b,3R-2b)$. It too labels $B$, since $R\equiv t\pmod2$
  and $b\equiv x\pmod2$.
* Otherwise $(R,b,-t,-x)$ either gives a four or forces $-x\prec-t$.
  Hence $-w\prec-x\prec-t$ and we record
  $(-w,-t,w-2t,2w-3t)$. As $Y\equiv t\pmod4$ and $x,t$ have
  opposite parity, $w-t\equiv2\pmod4$. Thus the demand labels $V$.

For the three demands respectively the target pairs are
$$
 (K+r,2K+y+2r),\quad (x+2b,3x/2+5b/2),\quad
 (K+y+r-h+b,5K/2+3y+5r/2-2h+3b/2).
$$
They lie in $I\times J$ since $2s\le y\le7s$.

For each $u,h$ use the same parameter choices even if an initial four
was recorded, taking $i=0$ in that event. There are at least $s/8$ choices
each for $u,h,r$ and $s/32$ for $b$ (one residue modulo eight). This
gives at least $s^4/16384$ records with multiplicities.

Each record has at most $60s^2$ preimages. For the initial four, $u,h$
are fixed. For $(x-2Y,-Y,-x,-w)$, choose $i,h,b$ and recover $y,u,r$.
For $(R,b,-t,-x)$, choose $i,u,h$ and recover $r$. In the first demand
$x,y$ are fixed, so choose $i,h,b$. In the second demand $b,R$ determine
$x$, so choose $i,u,h$. In the third $w,t$ are fixed, and choosing
$i,u,h$ determines $Y,x,b,r$. Even counting all six types separately
costs at most $(1+3+3+3+3+3)(s+1)^2<60s^2$.
Consequently the sum of the four count and the three nonpreferred
demand counts is at least $s^2/(60\cdot16384)$. This proves the
proposition by the choice of preferences.

**Scope.** The obstruction concerns a simultaneous positive-demand
rule. It does not exclude repairs introducing a later switch of order
between, for example, the targets near $3K/2$ and those near $2K$.
There are orders with these block comparisons and no four in any finite
window. For example in $[-3K,3K]$ take $[0,K]$ in a binary order, all the negatives in its inverse, the positives beyond $2K$ in the first order, and $(K,2K]$ in the inverse. Each binary order puts one child of each dyadic class entirely before the other, so excludes ordered triples. The first two blocks together avoid four, as do the last two together. Indeed only two terms in each block could work and the two pairs require the same orientation where the progression first splits.

Any four crossing from the first two blocks to the last two would have positive step. Its terms in the first two blocks must lie in just one of them, as must its terms in the last two blocks, by the numerical ranges. There must be two in each. For $a,b\ge0$ in the first block, $c=2b-a\le 2K$, which puts the final pair in the last block. For $a,b<0$ in the second block, $d=2c-b>2K$, so the final pair lies in the third block. Both give opposite orientations, a contradiction.

For a positive fresh leaf of [the listing construction](README.md), take coordinates in that residue class starting at its least nonnegative representative, with $K$ here the largest coordinate of the initial positive visit. For sufficiently large such $K$, the next negative visit includes $N$ and the positive targets are later. Hence a change of order confined to those two visits, preserving their sets, cannot maintain the second invariant of Section 3 for **all** progressions with no exceptions while avoiding four. All the demands used here have positive last coordinate, so even the stated exception (1) in those coordinates cannot excuse them. The obstruction allows arbitrary order inside the visits. It leaves open repairs that change their membership or weaken the invariant.

[Finite tests](interleave_checks.py) and [output](interleave_checks.txt) check the congruences, ranges and multiplicities for selected parameters. They do not prove the uniform assertion.
