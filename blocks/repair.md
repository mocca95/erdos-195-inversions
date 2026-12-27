# A finite obstruction to rearranging the exceptional sets

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Use [the construction](README.md) with a slightly larger reserve. On a
fresh leaf $C$ of cutoff $K$ reserve all labels in $C\cap[-40K,40K]$
after its stage, including unused ones. The old definition of
$W=C\cap[-5K,K]$ is unchanged. Choose the next minimum depth large
enough to separate the enlarged reserve and every next cutoff above
its largest magnitude. The separation and budget arguments are unchanged.
By skipping ahead when partitioning reserve-free subtrees we may require
$K\ge2^{20}q$ on every fresh leaf, where $q$ is its modulus. Indeed in stage $s$ we may take $e(T_j)/B_s$ smaller than the weight of the subtree and $3F(T_j)/(2B_s)\ge 2^{20}$ before starting its partition. The largest admissible dyadic length then exceeds $e(T_j)/(2B_s)$.

**Claim.** Even if the labels of each $W$ are put in *any* permutation
of their own positions, independently and simultaneously for all the
sets, the resulting listing contains a four. The permutations may mix
the signs and need not respect the original groups or tree orders.

We prove a finite statement on one fresh **positive** leaf $C$. Define
$$
 X=C\cap[-18K,-5K),\quad W=C\cap[-5K,K],\quad
 Y=C\cap(K,30K].
$$
Assume the following on an arbitrary order of $X\cup W\cup Y$.

1. All labels of $X\cup W$ precede all labels of $Y$.
2. On $X$ the order is binary with child $B$ before $E$ at each node
   inside $C$. On $Y$ it uses the opposite preferences, $E$ before $B$.
   Depths and nodes below refer to the tree rooted at $C$.
3. At least $2K/q-1$ labels of $W$ precede every label of $X$.

These hold before and after the allowed rearrangements. The positive
visit in stage $s$ and the first negative group in stage $s+1$ together give all labels in
$C\cap[-K,K]$ before $X$. Stage $s+1$ also covers $X$ and
the rest of $W$, while stage $s+2$ covers $Y$.
All splits among the labels under consideration are interior in these
later partitions by separation of the enlarged reserve. In stage $s+1$ the labels of $X$ belong to the second group. No other rearranged set
meets $X$ or $Y$. For earlier sets this follows from freshness and for
later ones from the enlarged reserve.

Suppose there is no four. We use two consequences of the positive order.

* If $b\in W$ lies in $B$ at a node and $z\in C\cap[-13K,-12K]$
  in $E$ at the same node, then $b\prec z$. Otherwise
  $z,b,2b-z,3b-2z$ is a four. The last two labels belong to $Y$,
  since $2b-z\ge2K$ and $3b-2z\le29K$, and lie in $E,B$ respectively.
* If $b\in W$, $b\le K/10$, lies in $E$ at a node and
  $a\in C\cap[9K/10,K]$ lies in its $B$, then $a\prec b$.
  Otherwise $b,a,2a-b,3a-2b$ is a four. Again the last two are in
  $Y$ and ordered there, since $2a-b\ge17K/10$ and $3a-2b\le13K$.

We now show that most of $W$ must follow at least one member of $X$.
In the $B$ child of a node $h$ number the sixteen subnodes four levels
below that child from $0$ to $15$ in the order of $X$. A node of
odd index is the $E$ child of its parent, with preceding sibling
the node one index lower. Take thresholds
$$
 t_1=-21K/10,\qquad t_2=-13K/20,\qquad t_3=K/10.
$$
For $j=1,2,3$ and each $h$ of depth at most $2+4(3-j)$, choose
$L(h,j)$ in $C\cap[-13K,-12K]$ at index $16-4j$ in that $B$
child. All these nodes have relative depth at most 15, and all intervals
from which we choose a representative have length at least $K/10$.
The bound on $K/q$ ensures the required representatives exist.

We prove by induction on $j$ that if $b\in W$ belongs to the $E$
child of such an $h$ and $b\le t_j$, then $L(h,j)\prec b$.
Choose $a\in C\cap[9K/10,K]$ so that $c=2b-a$ occupies index
$19-4j$ in the $B$ child of $h$. This prescribes one residue for
$a$ at relative depth at most 15, in $B$ itself. Thus $a\prec b$.
Set $d=3b-2a$. We have
$$
            -17K\le d<c<b,\qquad d\in E,\quad c\in B.
$$
For $j=1$, $c\le-51K/10$, so $c,d\in X$ and
$L(h,1)\prec c\prec d$. This forces $c\prec b$, proving the
first step.

For $j\ge2$ we have $c\le 2t_j-9K/10\le t_{j-1}$.
First $c\prec L(h,j-1)$ because its index is strictly smaller than
$16-4(j-1)$. If $c\in X$, use the order of $X$ directly. If
$c\in W$, use the first consequence above at the split of $c$
and the marker. In turn $L(h,j-1)\prec d$ by the order of $X$
if $d\in X$, or by induction at $h$ if $d\in W$.

It remains to put $L(h,j)$ before $c$. This follows from their indices
if $c\in X$. Otherwise the odd index of $c$ puts it in the $E$ child
of a node $g$ four levels below $h$. The induction hypothesis there
gives $L(g,j-1)\prec c$. This new marker is in the preceding sibling
of the subnode of $c$, at index $18-4j$ in the $B$ child of $h$.
Hence $L(h,j)\prec L(g,j-1)$. We now have
$L(h,j)\prec c\prec d$. Since $a\prec b$, avoiding a four forces
$c\prec b$, completing the induction.

Apply $j=3$ to all nodes of depths zero, one and two. Every $b\in W$
with $b\le K/10$ preceding all of $X$ must follow the $B$ branch
at all three levels. Such a class contributes at most $6K/(8q)+1$
labels. Even allowing every $b>K/10$ adds at most $9K/(10q)+1$.
Together these are fewer than $2K/q-1$, a contradiction.

This obstruction uses the fixed relative order on two bounded portions
of the outside labels, and the number of early positions available.
It does not exclude repairs changing those data. In particular it is
not an obstruction to a general enumeration.

## Disjoint fours survive every such rearrangement

Choose the stronger cutoff $K\ge2^{24}q$ and an odd integer
$K/(2^{21}q)\le u\le K/(2^{20}q)$. Partition $C$ into $u$ classes
modulo $uq$. In any one class each relative depth-$m$ subnode of $C$
is represented by a residue modulo $2^m u q$, since $u$ is odd.
All affine expressions used above preserve membership in this class.
Consequently the argument through the induction in the finite obstruction
applies inside each such class, with $uq$ in place of $q$, whenever
it contains no four. No lower bound on the number of early positions
in the individual class is needed to deduce the upper bound.

Write $Z=K/(uq)\ge2^{20}$ and let $v$ be the number of classes
containing a four in $X\cup W\cup Y$. Each of the other classes
contributes at most $1.65 Z+2$ early positions. Even a class with
a four contributes at most $6Z+1$. Thus
$$
       2uZ-1\le (u-v)(1.65 Z+2)+v(6Z+1)
$$
implies $v\ge u/20$. Selecting a four per such class gives at least
$K/(20\cdot2^{21}q)$ pairwise disjoint fours after any rearrangement.

The full enlarged reserves of all fresh leaves are pairwise disjoint.
At stage $n$ one may deepen the isolated leaves until their total
binary weight (sum of reciprocal moduli) is at most $2^{-n}$.
Hence in each fixed dyadic class of modulus $Q$, for every sufficiently
late positive stage the fresh leaves inside have total weight at least
$1/(2Q)$. A set meeting every four must pay reciprocal weight at least
$1/(30K)$ per selected four except possibly one selected four containing
zero, since all selected fours are pairwise disjoint. Its nonzero members in that class
therefore have divergent sum of reciprocal magnitudes, even after any
of the allowed rearrangements.

## A quadratic count and stability

Set $T=K/q\ge2^{24}$. There are at least $T/2^{23}$ odd integers $u$
in $[T/2^{21},T/2^{20}]$. For each of them we obtained at least
$T/(20\cdot2^{21})$ fours with step divisible by $uq$. A fixed four
of step $r$ can occur for at most $2^{25}$ of the moduli, since
$1\le |r|/(uq)\le16K/(uq)\le 2^{25}$ and this integer determines
$u$. Thus at least
$$
                      \frac{T^2}{20\cdot2^{69}}
$$
distinct fours survive in $X\cup W\cup Y$.

There is also a version allowing comparison errors. Fix $P\subset W$
of size at least $2T-1$. Count a pair as an error if it violates
$P\prec X$, $X\cup W\prec Y$, or the assigned orders on $X,Y$
at any of the first fifteen levels. These comparisons suffice for
the induction above. Let $M$ be the number of fours and $E_0$ the
number of errors. For each odd $u$ count a class as bad when it
contains a four or both ends of an error. On the other classes the
same upper bound applies to the size of the intersection with $P$.
Consequently at least $u/20$ classes are bad. For a fixed pair the
nonzero absolute difference divided by $uq$ is at most $48\cdot2^{21}$
whenever that pair occurs within a class. This bounds the number
of admissible moduli for each error. The same count gives
$$
                  M+E_0\ \ge\ \frac{T^2}{20\cdot48\cdot2^{65}}.
$$

[Finite checks](repair_checks.py) test the indices, interval bounds,
residue restrictions and disjointness count. [Output](repair_checks.txt).
