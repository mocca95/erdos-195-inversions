# Finite components and a thin set of final pairs in a listing of the integers

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Here a listing is a bijection from the natural numbers, and a four is a subsequence
$a,b,c,d$ in arithmetic progression with nonzero step of either sign. Our
construction adapts [M. V. Prizmic, sections 5–7](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf).
It uses his two groups in a negative visit, even though we omit no integers.
We allow leaves at different depths and reserve entire sets of possible
witnesses before choosing the next partition.

Prizmic obtains a four-free listing after deleting a density-zero set of negatives. A. Ledesma Márquez already gives finite disjoint sets containing the fours, exclusion of five and quantitative spacing results for the endpoints and steps in [gauge_exceptions](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/Universal.lean), see also [the sets measured](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/Colours.lean). His [half_line_dense](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/HalfLine.lean) gives a sign restriction with sparsity along a subsequence of radii. We study the two **last** terms together on a single ray, with uniform control on translated intervals, and the cost of hitting the fours.

**Theorem.** Suppose $e(n)>0$ decreases weakly to zero, $n e(n)$ is
nondecreasing, and $\sum_{n\ge1}e(n)/n=\infty$. There are a listing of
$\mathbb Z$ and a set $D$ of strictly negative integers such that

* $|D\cap[-n,-1]|\le n e(n)$ for every positive integer $n$. In fact, for intervals $I$ of $n$ consecutive integers,
  $$
           \sup_I|D\cap I|\le\max(1,n e(n)),\qquad \sup_I|D\cap I|=o(n e(n)).
  $$
* Every four has $c,d\in D$ and negative step.
* There are pairwise disjoint finite sets $W_i$, each the intersection of a
  residue class modulo a power of two with an interval, such that each four
  is contained in some $W_i$. In particular each label participates in only
  finitely many fours. For each fixed 2-adic valuation of the step there
  are only finitely many fours.
* There is no monotone five. Moreover, designate in advance one child of every dyadic residue class. At the class where the terms of a four first split, its first and third terms always belong to the designated child.
* In this same listing every set $S$ of labels meeting every four satisfies
  $$
        \sum_{x\in S\cap A,\ x<0}\frac{1}{|x|}=\infty
  $$
  for **every** residue class $A$ modulo every positive integer. It is enough to meet all the fours contained in $A$ to obtain the conclusion for that class. In fact it suffices to hit the fours entirely in the negative part of that class.

The proof also permits arbitrary prescribed lower bounds tending to infinity
for the valuations allowed at successive stages. A finite list of labels
can be protected by including them in the initial reserve. Deleting $D$
gives a four-free listing containing all nonnegative integers. As an example,
one may take $e(n)=1/(\log n\log\log n)$ for large $n$, continuing it
constantly to the left from a sufficiently large index. Fixed finite
iterations of further logarithms work as well.

Indeed for any interval containing $n$ integers, the number of fours
inside is $o((n e(n))^2)$ uniformly, since the last pair determines
the progression. The number of such fours through any one fixed label is $o(n e(n))$
uniformly by choosing its position and one other label in the final pair.

The condition on the series is necessary for the combination of the
upper bound on $D$ and the hitting conclusion above. If the series
converges, summation by parts gives a finite reciprocal sum for $D$
itself. The necessity of a divergent sum
for the sufficient criteria in Prizmic's paper is his Corollary 33. We do
not claim necessity for general listings. Our construction leaves fours
and does not decide Erdős problem 195.

## 1. Choosing variable depths

Write $F(n)=n e(n)$. This function is unbounded, since otherwise
$\sum e(n)/n$ would converge. There is a sequence of positive integers
$T_1,T_2,\ldots$ such that
$$
 T_{j+1}\ge 32T_j,\qquad F(T_{j+1})\ge2F(T_j),\qquad F(T_1)\ge 8,
 \qquad \sum_j e(T_j)=\infty.
$$
Indeed, the sum on $32^k$ diverges by grouping the original series
between consecutive powers. Take a sufficiently late first power and
thereafter the first power at which $F$ has doubled. Between one
selection and the next, the sum of the discarded and selected ratios
starting at $T_j$ and ending strictly before $T_{j+1}$ is at most
$2e(T_j)\sum_{i\ge0}32^{-i}$.

At stage $s=1,2,\ldots$ set $B_s=128s$. Use each index at most once in increasing order and put $K_j=3T_j$.
For a residue class $C_j$ modulo $2^{m_j}$ with
$2^{-m_j}\le e(T_j)/B_s$, put
$$
 W_j=C_j\cap[-5K_j,K_j],\qquad
 D_j=C_j\cap[-5K_j,-T_j).
$$
A leaf may use an index without requiring either set, or indices may be
skipped. A used $D_j$ has size at most
$15T_j2^{-m_j}+1\le F(T_j)/4$. Thus $D=\bigcup_j D_j$ meets the
theorem's bound, by summing a geometric series through the last index
with $T_j\le n$. For a translated interval of length $n$, the sets with $T_j\le n$
contribute at most $F(n)/2$ in total. The intervals of magnitudes $(T_j,15T_j]$ are pairwise
disjoint and the gaps after $T_j$'s interval are at least $17T_j$.
Thus at most one with $T_j>n$ can meet the translated interval, and
its contribution is at most $1+n e(n)/128$. For $F(n)\ge8$ this
suffices. For $F(n)<8$ only the latter contribution occurs and it is
less than two. To see the little-oh bound, fix $s_0$. On stages
$s\ge s_0$ we have $|D_j|\le 15F(T_j)/B_{s_0}+1$. The sum through
$T_j\le n$ is at most $30F(n)/B_{s_0}+O(\log(2+F(n)))$ by doubling.
For the one larger index replace $128$ by $B_{s_0}$ as well. Earlier
stages contribute a fixed finite set. Divide by $F(n)$, let $n$ tend
to infinity and then let $s_0$ tend to infinity.

A node at depth $m$ is a class modulo $2^m$. Its children are the two
classes modulo $2^{m+1}$ inside it. Give each node an ordering of its
children. A whole subtree can be partitioned into finitely many leaves
in this order, taking consecutive available indices $j$ and assigning
one to each leaf so the above bound on $2^{-m_j}$ holds. To see this,
represent the subtree by an interval of length $2^{-m}$, with the
ordered children given by its left and right halves. At each step take
the largest dyadic length at most $\min(2^{-m},e(T_j)/B_s)$. These
lengths are nonincreasing, so the part already used and the whole length
are integer multiples of the new length. The next interval is therefore
a node and cannot overshoot. The sum of the offered lengths diverges,
so the partition terminates exactly. This argument works with every tail
of the sequence, since $B_s$ is fixed during a stage. One may skip ahead before a partition so that
$e(T_j)/B_s<2^{-m}$ and $F(T_j)$ is arbitrarily large.

## 2. Stages, reservations and the order inside a stage

Count zero as positive. Start with a finite reserve $R$ containing any
labels to be protected, possibly empty, and an empty listing. Alternate
finite stages of signs $+,-,+,-,\ldots$. A node whose preferences have
been fixed has a child $E$ preferred on the positive side and the other
child $B$ preferred on the negative side. These letters always refer
to the node being considered. Only the splits fixed inside fresh leaves
will need to respect the advance designations.

At the beginning of each stage choose a common minimum depth $L$,
larger than every depth at which preferences have been fixed and every
previous partition depth, at least the stage number, and so large that
each node at depth $L$ contains at most one element of $R$. Require also $|R|2^{-L}\le 2^{-s}$. Fix freely
any missing preferences above that depth. Skip enough indices so that
all new cutoffs $K_j$ exceed every previous $5K_i$, the magnitudes in
$R$, and the stage number.

Partition into leaves with increasing cutoffs, visiting the **less**
preferred child first for the current sign. Start with the nodes at
depth $L$ in this order.

* A node disjoint from $R$ is partitioned by section 1, choosing missing
  preferences at its interior nodes freely. Its resulting leaves are
  called fresh.
* In a node containing one reserved label $z$, use the next available
  cutoff $K_j$ for a descendant containing $z$, chosen so deep that
  this descendant contains only $z$ in $[-K_j,K_j]$. At every descent
  choose the child containing $z$ as the less preferred one. This
  descendant is the first leaf of that subtree and is called isolated.
  Partition its finitely many sibling subtrees along this path in
  traversal order by the preceding rule.

All instructions are finite. A stage lists all previously unlisted labels
of its sign in each leaf of magnitude at most the cutoff. The order of
the leaves for assigning cutoffs is **reversed** when listing labels,
subject to the grouping rule below. If $U$ is the greatest magnitude
listed before the stage (zero if empty), we have the following saturation
property at every interior node of the partition. For any new label $y$
in its less preferred child, all labels $x$ of the stage sign in its
preferred child with $|x|\le2|y|+U$ are listed by the end of the stage.
Indeed, their cutoffs are at least three times that of $y$. This property
refers only to inclusion. When it is used with $x=2y-z$, the bound on $|x|$ follows from $|z|\le U$ if $z$ is old, and from the common sign of $z,y,x$ if $z$ is also new.

Within each fresh leaf list by a binary order, choosing at each split
the designated child first. Call this first child $B$ and fix the other child as
$E$ at every node separating two members of $W_j$. This uses only
finitely many nodes. Such assignments are free since the leaf lies
strictly below all earlier decisions. Binary orders are total by the
lexicographic rule of comparing the first differing child. A fresh leaf
contains no earlier labels.

There is one change to the listing order. In a negative stage, within
each fresh leaf $C$ of the immediately preceding positive stage with
cutoff $K$, list the new negatives of magnitude at most $K$ as a first
group $G$, before the remaining new negatives $H$ there. Within $G$
use the binary order preferring $E$. Within $H$ keep the originally
specified order. This is a well-defined replacement inside a contiguous
subtree. All labels of $G$ are in the reserve and therefore occur singly
in isolated leaves of the current partition. The two labels of any pair
in $G$ are separated at a node with preferences fixed in the preceding
stage. Within $H$ the negative preference $B$ is first at all interior
nodes inside $C$.

At the end add to $R$ all newly listed labels and every $W_j$ from
fresh leaves of the stage, including labels not yet listed. Previously
reserved labels remain reserved. Hence all the $W_j$ are disjoint.
The first cutoff in each stage guarantees exhaustion. We have constructed
a listing of all integers.

## 3. Verification at one node

The four labels of an arithmetic progression alternate children in the
node $h$ where consecutive terms split, at depth the 2-adic valuation
of the step. We need only check the order restricted to this node.
Call a progression exceptional if for some fresh leaf $C_j$ containing
$h$ we have
$$
        |a|,|b|\le K_j,\qquad -5K_j\le d<-K_j.                 \tag{1}
$$
This is a numerical condition, without assuming the progression occurs
in order. It implies $-5K_j\le d<c<-K_j/3$, since
$c=(a+2d)/3$ and $a>d$. In particular all four terms lie in $W_j$
and the last two in $D_j$.

From the first stage where $h$ is interior to the partition, it remains
interior forever. Here interior means strictly above the leaves in the finite tree, so the two children are separated by the partition. At all such stages except possibly the first, the
stage order on $h$ puts the preferred child before the other, since
any replacement by two groups is strictly below $h$. Call this the
ordinary order at $h$.

We maintain two assertions for nonexceptional progressions splitting
at $h$.

1. If $a,b,c$ have been listed in that order, then $d$ precedes $c$.
2. If $a,b$ have been listed in that order and $c,d$ are both unlisted
   and of one sign, then $b$ belongs to the child preferred by that sign.

**Ordinary stage.** Assume both assertions before the stage. To prove
the first one take $c$ new. If $d$ has the other sign, then $a,b,c$
are of the stage sign and $|d|\le|a|$. They cannot all be new, by
alternation of children. The intervening stage of the opposite sign
after the stage of $a$ already listed $d$. Otherwise suppose $d$ has
the stage sign and is not in the old prefix. If $b$ is old, assertion
2 gives its preferred child. If new, it is preferred since $b$ precedes
$c$. Thus $c$ is less preferred and $d$ preferred. Saturation gives
$d$ by $|d|\le2|c|+U$, and the stage order puts it before $c$.

For assertion 2 take $b$ new and $c,d$ unlisted. If they have the
stage sign, a less preferred $b$ would force $c$ by saturation, since
$|c|\le2|b|+U$. Otherwise $a,b$ have the stage sign and $|c|\le|a|$.
If $a$ were old, the intervening stage would already have listed $c$.
Thus $a,b$ are both new and $b$ is less preferred, as required for the
other sign.

**Initialization.** Immediately before the first interior stage, if at
least two labels in $h$ have been listed, they must come from a fresh
leaf containing $h$ in the immediately preceding stage. Indeed, the
first occurrence of two listed labels forces interior status at the
very next stage by separation of the reserve. An isolated leaf contains
at most one listed label there, as its cutoff exceeds all previous
magnitudes. A fresh leaf is empty of previous labels. The same
observations show there was no ordered triple in $h$ before the first
interior stage, since in a fresh leaf the child order precludes it.

If there is at most one prior label, both assertions are automatic
before that stage. If the preceding leaf was fresh and negative,
the two assertions also hold. For the second, an ordered pair there
has $b\in E$. This suffices if $c,d$ are positive. If both are
negative and unlisted, then $d<-K$ and $|d|=|3b-2a|\le5K$ with
$|a|,|b|\le K$, an exception. In these cases use the ordinary stage
argument unless the replacement by groups applies at $h$.

**Positive leaf followed by two negative groups.** This includes the
case of at most one prior label whenever the grouping applies at $h$.
Within $h$ the prior labels are precisely its nonnegative labels through
$K$ in the order $B,E$. The two groups of new negatives have orders
$E,B$ for $G$ and $B,E$ for $H$. Here and below a child order makes
no assertion if a child is empty.

For assertion 1 take $c$ new. If $d$ is nonnegative, the three negative
terms decrease in magnitude. A transition from $H$ to $G$ is out of order, so all three must belong to the same group, which is impossible. Suppose $d$ is negative. If $c\in G$, then
$|a|,|b|\le K$ and $|d|\le5K$, so $d$ is in $G$ unless (1) holds.
The child of $b$ is $E$, by the old order if $b$ was old and by
$b\prec c$ in $G$ otherwise. Thus $d$ precedes $c$ in $G$.
If $c\in H$ lies in $E$, saturation gives $d$ in the preferred
child $B$, before $c$. If $c\in H$ lies in $B$, the label $b\in E$
cannot be in $H$. Hence $|a|,|b|\le K$ and $d<c<-K$, giving (1).

For assertion 2, if $c,d$ are unlisted negatives, $b$ cannot be old,
since two old nonnegative terms give $c\ge-K$. A new $b\in E$
would force $c$ by saturation. If $c,d$ are unlisted positives,
then $c>K$. An old $b$ belongs to $E$ by the old pair order. A new
$b$ entails $a<b<0$, and $|a|>K$. Thus both are in $H$ in that order
and $b\in E$. Both assertions hold at the end of this stage.

This proves that all fours satisfy (1). For a fixed depth, only finitely
many fresh leaves can have that depth or less. This establishes the
valuation assertion and the confinement of the fours. Every member of a
fresh $W_j$ from stage $s$ is listed by stage $s+2$, since all later
cutoffs exceed $5K_j$. To require a lower bound $r_i$ on step valuation
for fours completed in stage $i$, take $L$ in stage $s$ at least
$\max(r_s,r_{s+1},r_{s+2})$.

## 4. No five and the limit of local repair

We can specify precisely which progressions satisfying (1) occur.
Use the child names at the splitting node $h$. In the visit creating
the fresh leaf, $B$ is the designated child. In later visits the node
is interior since it separates members of the reserve.

* For a positive fresh leaf the necessary and sufficient conditions are
  $a\ge0$ and $a\in B$. Indeed $d$ is in $H$. If $a<0$, then
  $a,b$ are both in $G$. A third term there is impossible in order,
  and $c,d$ in $H$ would require the opposite orientation from $a,b$.
  If $a,b\ge0$, then $c\ge-K$ so $c\in G$, and only the comparison
  of $a,b$ is needed. If $a\ge0>b$, then $b\in G$. Either $b,c$
  belong to $G$ or $c,d$ belong to $H$. The first case requires
  $b\in E$ and the second $c\in B$, each equivalent to $a\in B$
  and sufficient.
* For a negative fresh leaf the conditions are $a<0$, $c<-K$ and
  $a\in B$. Indeed if $c\ge-K$, it is listed in the creating visit.
  No prior members of the leaf and no ordered triple in that visit
  are possible. If $c<-K$, then $b=(a+c)/2<0$ so $b$ is listed
  in that visit and $a$ must be there too. The pair $c,d$ is listed
  together on the next negative visit, in the ordinary order at $h$.
  Both pair comparisons are equivalent to $a\in B$.

Thus in every four the first and third terms lie in the designated
child and the second and fourth in its sibling. A five would impose
both requirements on its second term at the same node by taking its
two consecutive fours.

The components cannot simply be permuted independently on the strength
of containment. An order change may create a previously absent four
crossing two sets. For example $0,2,1,3$ on four labels avoids both
directions of the only progression. Reversing the middle two labels
creates a four meeting both the changed set and its complement. For
the construction above there is an additional obstruction to a simple
two-group repair. At a positive fresh leaf the progression with
$0\le a,b\le K$, $c\in G$, $d\in H$ is present whenever the split puts
$a$ in $B$ and $b$ in $E$. For large $K/2^m$, where $m$ is the leaf
depth, one can take $0.85K<a<0.90K$ in $B$ and
$0.05K<b<0.10K$ in $E$ at the root of that leaf. Then
$-K<c<0$ and $d<-K$. This example persists for either preference
and arbitrary orders inside $G,H$, provided the positive visit still puts $B$ before $E$ at the root. We can ensure
$K/2^m$ arbitrarily large on every fresh leaf by skipping ahead
before partitioning a reserve-free subtree as allowed in section 1.
For the largest dyadic length there, $2^{-m}>e(T_j)/(2B_s)$.
A repair which preserves those sign and size groups and only changes
their inner preferences cannot yield a four-free listing.

## 5. The reciprocal cost of deleting all fours

Fix a residue class $A$ modulo $2^\ell u$, where $u$ is odd. At
every sufficiently late positive stage the leaves of depth at least
$\ell$ in its prescribed dyadic class have total weight $2^{-\ell}$,
where a leaf of depth $m$ has weight $2^{-m}$. The isolated leaves
in the entire partition have weight at most $|R|2^{-L}\le2^{-s}$.
Thus the sum of the weights of the fresh leaves in question diverges.

Take such a fresh leaf of modulus $q=2^m$ and cutoff $K=3T_j$.
Choose $a,b$ as at the end of Section 4, imposing membership in $A$
as well. The root children $B,E$ of this leaf each meet $A$ in a
class modulo $2qu$ by the Chinese remainder theorem. The two open
intervals for $a,b$ have length $K/20$ each, so there are at least
$K/(40qu)-1$ choices on each side. Pair them in numerical order up
to the smaller count. The pairs differ by simultaneous translations
by $2qu$. Thus $c=2b-a,d=3b-2a$ also translate by that amount.
The ranges of $a,b,c,d$ are disjoint, since
$$
          -0.8K<c<-0.65K,\qquad -1.65K<d<-1.4K .
$$
This gives disjoint fours in $A$, and they remain disjoint across
leaves and stages by the reserve. Each four costs a hitting set at
least $1/(5K)$ in reciprocal sum, since none of its members is zero.
The lower bound per leaf is therefore
$$
                 \frac{2^{-m}}{200u}-\frac1{5K}.
$$
The second terms are summable over all used indices. The first terms
have divergent sum. This proves divergence for the mixed-sign
family when either sign of the deleted label is counted.

Repeat on negative stages to force the cost on the negative ray
alone. Now take $-0.10K<a<-0.05K$ in $B$ and
$-0.90K<b<-0.85K$ in $E$. Then
$$
          -1.75K<c<-1.60K,\qquad -2.60K<d<-2.35K.
$$
All four labels are negative. By Section 4 they occur in order.
The counts, disjointness and cost estimates are identical.
This proves the last assertion of the theorem for the constructed
listing. It places no requirement on deletions for other listings.

[A local obstruction to repairing a positive visit](interleave.md) treats the stronger attempt to reorder the first two visits arbitrarily while maintaining the positive-demand condition without exceptions. It uses only short bands of labels.

[A finite obstruction to rearranging the exceptional sets](repair.md) enlarges the reserve, leaving the sets $W_j$ unchanged for a given leaf and cutoff. In this variant, even after simultaneously permuting the labels in each $W_j$ among their own positions in any way, there are quadratically many fours in the local window of each positive fresh leaf in terms of $K_j/2^{m_j}$. The divergence conclusion after these rearrangements counts both signs and concerns dyadic classes.

[Arbitrary reinsertion of the deleted negatives](relocation.md) keeps the order outside $D$ and allows every possible placement of the deleted labels, even among labels of different components. With either reserve, eighteen four-term progressions in 43 sites preclude any such completion. The same obstruction applies to the orders in Prizmic's proof with his explicit powers of 100. In every residue class the sum of reciprocal magnitudes of any set meeting all the resulting fours is infinite, counting both signs. The proof uses the table directly.

[A single missing label](single.md) can already force a four in Prizmic's explicit orders. Within each positive stage class, all but logarithmically many of the missing labels with magnitude between $K$ and $2K$ have that property. This proof uses only two progressions and does not apply to the shorter initial negative group of the construction on this page.

[Maximality under insertion](maximal.md) modifies the construction so that **every** missing label is blocked by six strictly positive sites. The [ray construction](ray.md) can prescribe exactly a finite set of addable negatives. A separate [computer-assisted result](short.md) drops a group of comparisons in the reinsertion argument when the child preferences are fixed.

## Finite tests

Run `make blocks-tests` from the repository root with Python 3.10 or
later and assertions enabled. [The program](checks.py) tests the
partition budget, sample order restrictions, the forced pairs and the
disjoint families in residue classes. [Expected output](checks.txt).
The small orders test the order rules separately from the cutoff
bounds. The asymptotic claims follow from the proof.

## Further results

* [Long intact intervals](windows.md) gives a density-one maximal construction retaining long runs of negatives in every sufficiently large multiplicative window of ratio greater than $5/4$.
* [Simultaneous finite insertions](finite.md) constructs one listing of the nonnegative integers that accepts any finite set of negatives in a late block.
* [A tree of forced comparisons](tree.md) shows that the finite extension property need not pass to a listing of all integers, even when the addable sets are comeagre. It gives exact criteria on several infinite sets.

Run `make blocks-tests` in the repository root with Python 3.10+ and assertions enabled.
