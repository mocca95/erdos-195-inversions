# One permutation of the naturals that accepts every finite set of negatives

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Write $\mathbb N_0=\{0,1,\ldots\}$. A listing is a bijection from $\mathbb N_0$. An order is four-free if no four distinct integers $a,b,c,d$ with $b-a=c-b=d-c$ occur in that order. Throughout, a triple and a four mean arithmetic progressions in occurrence order with nonzero step. Both signs of the step count. An extension keeps **all** comparisons on the old set.

**Theorem.** There is a four-free listing $P$ of $\mathbb N_0$ with the following properties.

* For **every** finite set of negative integers, all of them can be inserted simultaneously as a single block at any sufficiently late finite cut of $P$, without creating a four.
* For a dense $G_\delta$ family of subsets of the negatives, all members of the subset can be inserted simultaneously in a four-free listing. In particular the negatives can be partitioned into two sets, each of which can be added in its entirety to the **same** $P$, separately.
* There is a four-free total order of $\mathbb Z$ of type $\omega+\omega^*$ that starts with $P$. The second part is the reverse of a listing. The order used for each late finite block in the first assertion is the restriction of this same second part.

More generally, prescribe any set $S$ of negative integers. We can arrange all these conclusions with $S$ in place of the negatives and $\mathbb N_0\cup S$ in place of $\mathbb Z$ in the total order assertion. For finite $S$ the second part is just finite, and in the partition assertion we allow empty parts. At the same time **each** negative integer $y\notin S$ is impossible to insert into $P$, even at an infinite cut. For each such $y$ and every modulus, infinitely many disjoint sets of six positive labels in its residue class witness the impossibility.

Here the topology on subsets of $S$ is the product topology on $\{0,1\}^S$, so a basic open set specifies finitely many membership decisions. The theorem leaves open whether the whole negative ray can be added in one listing. In the total order with $S$ infinite, every element of the second part has infinitely many predecessors.

The construction uses the dyadic orders and saturation method of [Ho](https://arxiv.org/abs/2609.12780) and [Prizmic](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf). For comparison, [Ledesma Márquez](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/SplitRays.lean) encodes the mixed comparisons for merging two rays. Our point here is to use the **same** signed residue classes, cutoffs and child choices for both rays, then reverse one of their orders. This is different from the [maximal order](maximal.md), where an infinite set of negatives is deliberately blocked.

## 1. Two orders constructed together

We form $P$ on $\mathbb N_0$ and $N$ on $S$, both in finite stages, before any reversal. For finite $S$ take the finite order obtained by the same rules. All comparisons in the construction of $N$ use the actual negative labels, not their absolute values. We use magnitudes only to bound the labels and describe the direction of a progression within a ray.

The nodes are classes modulo powers of two, starting at modulus one. Name the two children of each node $B,E$. In a $B$ order the child $B$ comes first at the first split, and likewise for $E$. The split of a pair of labels with difference $d$ is at depth $v_2(d)$. The terms of an arithmetic progression alternate children there. We assign only finitely many choices at each stage, permanently.

At each stage partition the integers into finitely many leaves of the binary tree as described below. Each leaf has a cutoff $K$. Write $U$ for the greatest magnitude already listed on either side, or zero initially. Require the first cutoff to exceed $4U$ and the stage number, and each next one to exceed four times its predecessor. Assign them in $B$ order. On each side append every new label in its domain of magnitude at most its leaf cutoff. Append by leaves in **reverse** order, namely $E$ order.

Consequently, at any split strictly above the leaves, if $w$ is new in $B$, then every label of the same ray in $E$ of magnitude at most $2|w|+U$ has already appeared before $w$. We call this saturation. All labels are eventually listed by the lower bound on the first cutoff.

Here are the partition details.

1. If there are forbidden negatives, request one such $y$ and a positive integer $M$ at this stage, scheduling every pair infinitely often. Otherwise omit the special leaf below. Take an initial depth $L$ strictly larger than all previous partition depths and assigned depths, with $2^L>4U+2|y|+2$ (use $y=0$ if no request). Fix any missing choices above this depth. Each class at depth $L$ contains at most one old label from both sides combined, and the class of a requested $y$ contains none.
2. Process these classes in cutoff order. A class without old labels, other than the requested class, may be a single fresh leaf. In a class with one old label $z$, choose the next cutoff $K$ and descend along $z$, always choosing its child as $B$, until the modulus exceeds $2K$. This first leaf has no other label of magnitude at most $K$. Make each sibling subtree along that path an ordinary fresh leaf and give these leaves their cutoffs in order.
3. At the requested class descend first along $y$ by the same $B$ rule to a power of two $q$ as large as needed. If $u$ is the odd part of $M$, require $M\mid qu$ and $q>2|y|$. Give the first leaf the cutoff $K=y+4qu$ by taking $q$ large enough to meet the preceding lower bounds. Again finish the sibling subtrees as ordinary fresh leaves.
4. In each ordinary fresh leaf both sides use $B$ order. In the special leaf use the rule of Section 2. Fix all choices needed within the leaves, in particular at every split of two included labels there. There is no conflict with earlier stages by the starting depth.

For the theorem about all negatives one can skip Section 2 entirely.

## 2. The optional special leaf

Use local indices $j$ for the labels $y+qj$, so index zero is absent. The positive labels through the cutoff have indices $1,\ldots,4u$. The negative labels present through the cutoff have indices in $[-4u+1,-1]$. The local binary tree in $j$ is precisely the tree below this leaf.

Start with $B$ order on both sides, with the following choices on indices. On each path fix only the finitely many levels needed to separate the indices in the visit, together with the explicit split at the multiples of four.

* The odd indices come before the even ones.
* Choose the path of $u$ last within the odds and that of $2u$ first within the evens, so these two positive indices are adjacent.
* At the node of multiples of four, put the multiples of eight in $E$. This node is off the path of $2u$ since $u$ is odd.

On the positive side only, interchange the adjacent $u,2u$. The only new comparison is $2u\prec u$. Any new ordered triple must use this pair in adjacent slots by adjacency in occurrence order, so the triple is $3u,2u,u$ or $2u,u,0$ in indices. The latter is absent. The first cannot extend in either direction inside the leaf in occurrence order, since $4u$ comes after $u$ and zero is absent. All increasing pairs in the positive group still go from $B$ to $E$ at their split.

The visit gives $3u\prec2u\prec u\prec4u$ on indices. The next stage includes the indices $8u,12u$, since $4(y+4qu)>y+12qu$. The assigned split at the multiples of four is now strictly above the leaves, so $8u\prec12u$ by $E$ order. Altogether the indices are
$$
                     3u,\ 2u,\ u,\ 4u,\ 8u,\ 12u
$$
in this order. A putative insertion of $y$ would have to precede index $u$ and follow index $4u$, by the progressions of steps $-qu$ and $4qu$. Each site is positive and congruent to $y$ modulo $M$. Repetitions allow arbitrarily large $q$ and therefore disjoint supports.

## 3. Within a ray

We use the following observations in **forward** $P,N$ order. Any claim about an increasing or decreasing progression in this section refers to magnitudes.

* In an ordered pair whose first magnitude is larger, inspect the stage of that larger label. If the split is strictly above the leaves then the larger label must lie in $E$, by saturation. If the split is inside a leaf, both labels are new in that leaf, since the smaller label must be included by the cutoff and cannot be old. The larger one then lies in $B$ except for the special interchanged pair in $P$.
* A decreasing triple is impossible except for $3u,2u,u$ in the special leaf of $P$. Indeed if the first term is at an exterior split, it must be in $E$ by the previous observation. At the stage of the second term, the third in $E$ must then precede the second in $B$ by saturation. A split exterior once remains so. For an interior split within a leaf at the first visit of the largest term, all three must appear in that leaf at this visit, giving the assertion by alternation and Section 2. In particular the exceptional triple cannot be followed by its continuation in the domain, since that continuation is $y$.
* For increasing progressions maintain two assertions. If $a,b,c$ have appeared in order, then $d$ precedes $c$. If $a,b$ have appeared in order and $c,d$ are still absent, $b$ belongs to $E$. Here all four labels of the progression must belong to the domain of the ray. Initially both assertions are vacuous. For a split inside a leaf, all listed labels there, old ones included, comprise at most one label or a fresh group. The assertions follow since increasing pairs in a fresh group go from $B$ to $E$, precluding a triple. For an exterior split take $c$ new. Unless $d$ is old, $b$ belongs to $E$, by the preceding assertion about pairs if old and the order of the new leaves if new. Thus $c$ is in $B$ and $d$ in $E$ with $|d|\le2|c|$, forcing $d$ before $c$ by saturation. For the pair assertion with $b$ new, if $b$ were in $B$ then $c$ in $E$ would already have appeared by $|c|\le2|b|$. Earlier conclusions persist.

Both rays are therefore four-free.

## 4. Joining the rays in a total order

Place all of $P$ before $N$ read backwards. A mixed four must have negative step. With three nonnegative labels it would begin with a decreasing triple of $P$ pointing to an element of $S$, impossible by Section 3. With three negative labels it would give a decreasing triple of magnitudes in forward $N$, also impossible.

The remaining case is
$$
       a,\ b,\ -x,\ -z,\qquad
       a>b\ge0,\quad z>x>0,\quad x=a-2b,\quad z=2x+b.
$$
We would need $a\prec b$ in $P$ and $-z\prec-x$ in forward $N$. The larger magnitudes of these two pairs are in opposite children of the common split. Thus the split cannot be exterior at both larger labels' visits, since both would have to belong to $E$.

If the positive pair is in a fresh leaf at the visit of $a$, then $x\le a$ puts $-x$ in that very visit on the other side. The earlier $-z$ is in the same leaf and must be new there too. Conversely, if the negative pair is in a fresh leaf at the visit of $-z$, then $b\le z$ puts $b$ there and likewise $a$. Thus both pairs use $B$ order in one leaf unless the positive pair was interchanged. Both larger labels cannot be in $B$. And the interchanged pair would have its next term at local index zero, the forbidden label $y$. This proves the total order assertion.

## 5. Realizing every finite addition at a late cut

Fix $v\in S$. Only finitely many triples $a\prec b\prec c$ of $P$ can occur with $v,a,b,c$ in arithmetic progression. Indeed if $a$ is listed in a stage strictly later than the stage of $v$ in $N$, the split of $v,a$ is exterior at that visit. The leaf of the old $v$ admits no new label on either side. If $a$ is in $B$, saturation puts $b=2a-v$ before it since $|v|\le U$. If $a$ is in $E$, then when $b$ in $B$ appears, $c=2b-a$ must precede it in $E$. Both alternatives are impossible.

Now let $F\subseteq S$ be finite. Choose a cut in $P$ after all first terms of the finitely many triples just described for $v\in F$. Also take it after all nonnegative sites of progressions with at least two distinct members of $F$. There are only finitely many such progressions since two values and their slots determine the rest. Insert $F$ at this cut in the reverse of its order in $N$. Any four with two or more members of $F$ would also be in the total order of Section 4. A single negative in a mixed four must be the first or the last term. The first case is excluded by the choice of cut and the last by Section 4. Every later finite cut works as well.

## 6. Infinite additions

For every integer $T\ge1$ fix a cut $c(T)$ as in Section 5 for all the members of $S$ of magnitude at most $T$. Choose these cuts strictly increasing, each after at least one entry, and write $U(T)$ for the largest nonnegative label through the cut. Take an integer $H(T)>3T+U(T)$.

Suppose $F\subseteq S$ has no member of magnitude in $(T,H(T)]$ for infinitely many $T$. Use such $T_1<T_2<\cdots$ with $T_{i+1}>H(T_i)$. Partition $F$ by magnitudes in $(T_{i-1},T_i]$, starting with $T_0=0$. Insert each block at $c(T_i)$ in reverse $N$ order. The cuts tend to infinity, so we obtain a listing. Each single block with $P$ is safe by Section 5.

A four using two or more blocks cannot be increasing in numerical value, since negative magnitudes increase between blocks. In a decreasing four with a nonnegative site, let $-x,-z$ be its first two negatives. If these belong to different blocks, with $-x$ in block $i$, their preceding nonnegative term is $z-2x>U(T_i)$, too large to precede $-x$. If they belong to the same block, a third negative would have magnitude $2z-x<2T_i$ and cannot belong to a later block. Finally, in an entirely negative four crossing blocks the largest three magnitudes have ratio of largest to smallest less than three, so they all lie in the same block. In forward $N$ these three would be a decreasing triple of magnitudes. This proves avoidance.

For each $n$ the union over $T\ge n$ of the conditions of missing $(T,H(T)]$ is open and dense, since each condition involves only finitely many sites and one may take $T$ beyond any fixed finite decisions. Their intersection is a dense $G_\delta$ by the Baire category theorem. For the partition assertion choose successive endpoints $T_{i+1}>H(T_i)$ and color the successive intervals of magnitudes alternately. Each color has infinitely many of the required gaps. For infinite $S$ take the endpoints large enough that each interval contains a magnitude from $S$, so both parts are infinite.

[Checks](finite_checks.py) test the special order, the mixed pairs and examples of joint insertion. [Output](finite_checks.txt). The proof does not depend on these tests.
