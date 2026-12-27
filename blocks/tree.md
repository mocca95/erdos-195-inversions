# Finite insertions need not give a listing of all integers

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Let $P$ be a four-free listing of $\mathbb N_0$. Call a set $F$ of negative integers **addable** if there exists a four-free listing of $\mathbb N_0\cup F$ keeping all the comparisons of $P$. A listing has order type $\omega$. A four is an arithmetic progression in occurrence order with nonzero step of either sign.

**Theorem.** There is a single $P$ with all the following properties.

1. Every finite $F$ is addable, even as one block at any sufficiently late cut. The negative integers have a fixed total order of type $\omega^*$ whose restriction works for each block. Placing all of them after $P$ in that order gives a four-free total order of $\mathbb Z$.
2. The addable sets contain a dense $G_\delta$ in the product topology, and the negative integers can be partitioned into two infinite addable sets.
3. For each $0<p\le1$, if each negative integer is selected independently with probability $p$, then almost surely the selected set is **not** addable. This still holds after removing finitely many selected integers. In particular no cofinite set of negatives is addable.
4. There is an infinite sequence $Y$ of distinct negatives such that for every $F\subseteq Y$,
$$
                 F\ \text{is addable}\quad\Longleftrightarrow\quad
                 Y\setminus F\ \text{is infinite}.
$$

Thus even one common order accepting all finite additions, with compatible orders on the added labels, need not accept all the negative integers in a listing. The obstruction in this example is an infinite strictly descending chain of positions. We have **not** shown that such chains are forced for an arbitrary $P$.

## 1. The forced comparison

Use the construction of [two simultaneous ray orders](finite.md) with $S$ equal to all negative integers. We change the special leaves. In a stage with target $y<0$, the leaf of $y$ will now be permitted to contain $y$ as an old label in $N$. It contains no other old label. Choose a power of two $q$ by descending along $y$ as in Section 1 of that note. Take $q>4|y|$ as large as necessary. Use the local index $j$ for $y+qj$.

* On the positive side use cutoff $y+4q$ and append the labels of indices $2,1,4,3$ in that order.
* On the negative side use cutoff $q/2$, so only $y$ itself is included. Append it if it is new.
* At the root of this leaf choose $E$ toward the even indices, in the evens toward the multiples of four, and in the odds toward $3\bmod 4$. Make any further necessary choices freely.

Take the smaller of the two cutoffs larger than four times the maximum of all earlier cutoffs and all earlier magnitudes, and larger than the stage number and 2. Subsequent leaves continue with cutoffs larger than four times the larger cutoff. Require also the usual lower bound at the start of every stage and make every cutoff greater than 2. All other leaves, including sibling subtrees along this descent, are treated as in the paired construction. When there is one old label and it is the target, use the special rule in place of its ordinary isolation.

Index $-1$ is the new negative label $y'=y-q$. It has not been listed in $N$ by the end of this stage. In $P$ indices 6 and 9 are listed at the next stage because $4(y+4q)>y+9q$. Their split is by now above the leaves and puts 6 before 9. Consequently in **any** four-free order that extends $P$ and includes both $y,y'$,
$$
                              y'\prec y .                     \tag{1}
$$
In fact the progression of indices $0,3,6,9$ forces index 3 before index zero. Then $2,1,0,-1$ forces index $-1$ before zero. The same implication holds regardless of which other negative labels are added.

## 2. Retaining the finite insertions

For this section assume each target is used only finitely many times, but allow an unlimited number of stages with distinct targets.

Saturation above the leaves in [the paired proof](finite.md#1-two-orders-constructed-together) holds on each side because of the separation of the two cutoffs from those of other leaves. Evaluate the two assertions at the end of each stage. The special negative side contains at most one label. In the special positive order $2,1,4,3$ there is no ordered arithmetic triple. The increasing pairs $(2,4),(1,4),(1,3)$ all end in $E$ at their split. The only other increasing pair, $(2,3)$, already has its third site 4 listed. Thus the two assertions on increasing progressions in [Section 3](finite.md#3-within-a-ray) hold, including for every split inside this leaf. Both rays are four-free, and neither has an ordered triple decreasing in magnitude.

The total order $P$ followed by reversed $N$ is still four-free. In the mixed case with two terms on each side, write the terms as $a,b,-x,-z$ as in [Section 4](finite.md#4-joining-the-rays-in-a-total-order). A split exterior at both larger visits is impossible as before. If the negative inversion is within a leaf, it is necessarily ordinary and fresh. Since $b\le z$, the same visit includes $b$, and $a\prec b$ puts $a$ there too. Conversely, if the positive inversion is within an ordinary leaf then $x\le a$ puts $-x$ there, and $-z$ is earlier in forward $N$ and therefore in that same fresh leaf. In either case the two larger labels cannot both lie in $B$. For a positive inversion in the special leaf the only possibilities are $(4,3)$, whose next site is positive, and $(2,1)$, whose next two indices are $0,-1$. Index zero appears before $-1$ in forward $N$, preventing the four.

For each fixed $v<0$, after its appearance in $N$ and the last request for $v$, every future leaf containing $v$ is isolated. The class of any different requested target contains no old label except possibly that target, by the starting depth. Hence the [argument of Section 5](finite.md#5-realizing-every-finite-addition-at-a-late-cut) excludes any triple $a\prec b\prec c$ of $P$ with $v,a,b,c$ in progression and $a$ appearing beyond those stages. This gives the same conclusion for late insertions of any finite subset. [Section 6](finite.md#6-infinite-additions) applies verbatim to give the dense $G_\delta$ and the partition.

## 3. A tree of requests

Begin with one vertex labeled $-1$. A vertex at depth $k\ge0$ will have $k+2$ children. Process the vertices by increasing depth, in order of creation at each depth. For a vertex labeled $y$, perform $k+2$ consecutive stages requesting $y$. Attach as its children the labels $y-q$ created in these stages, in order. All labels created are distinct. Indeed $q/2$ exceeds four times every previous cutoff and every previous child magnitude is smaller than the corresponding positive cutoff. There are finitely many vertices at each depth, so each request is eventually made and each vertex is a target only finitely often. This validates Section 2.

Any infinite downward path whose labels are all added would give a strictly descending sequence in a listing by (1), which is impossible. A cofinite set contains a tail of any fixed infinite path.

Now select the negative integers independently with probability $p>0$. Starting at any specified vertex of depth $k$, test whether it is selected, then move repeatedly to the first selected child, failing if there is none. The probability of never failing is
$$
      p\prod_{j=k}^\infty \left(1-(1-p)^{j+2}\right)
                 \ \ge\ p\prod_{j=0}^\infty\left(1-(1-p)^{j+2}\right)>0.
$$
This follows by independence on each newly examined group, and positivity by summability of the complementary probabilities. Take infinitely many disjoint subtrees, for example those rooted at the second children along the path of first children. The tests there are independent, with a common strictly positive lower bound. Almost surely at least one succeeds. A tail of the resulting infinite path survives any finite deletion. This proves the probability assertion without any measurability assumption on the family of addable sets, since failure of addability holds on a measurable event of probability one.

## 4. An exact criterion on a sequence

Follow the **last** child at every vertex, writing $y_1=-1,y_2,\ldots$ for its labels, and put $Y=\{y_i:i\ge1\}$. If only finitely many of them are omitted, (1) precludes insertion. For the other direction suppose $F\subseteq Y$ omits $y_{i+1}$ for infinitely many $i$.

Let $T_i=|y_i|$. Take the cut of $P$ at the end of the last stage requesting $y_i$, the stage creating $y_{i+1}$. Write $U_i$ for the largest magnitude listed on either side through this stage. This cut works in Section 2 for the finite addition of $y_1,\ldots,y_i$ or any subset. Indeed every such label has been included in $N$ and will never be requested again. Every nonnegative site of a four-term progression with two of them is at most $2T_i$, and all labels through that bound on the positive side have been covered. For $i>1$ this follows since the earlier positive cutoff creating $y_i$ was greater than $T_i$, and the positive label at that cutoff was listed. For $i=1$ it follows by the initial lower bound.

Use these cuts only for the indices $i$ with $y_{i+1}\notin F$. At each insert the still uninserted members of $F$ of magnitude at most $T_i$, in reverse $N$ order. Every later block starts, if nonempty, at magnitude at least $T_{i+2}>8U_i\ge3T_i+U_i$ by the next choice of modulus. The cuts tend to infinity. The argument for separated blocks in [Section 6](finite.md#6-infinite-additions) now gives a four-free listing, proving the equivalence.

## 5. All subsets of the vertex set

Write $V$ for the negative labels of the entire tree. We give an exact criterion for adding any $F\subseteq V$. In the product space $\{0,1\}^V$ the family of addable subsets is $G_\delta$ but **not** $F_\sigma$ (a countable union of closed sets).

Use one-based positions $p$ in $P$. For $-x\in V$ define $c_x$ to be the position of index 3 in the **last** request for $-x$. Any insertion must come after at least $c_x$ entries of $P$, by the comparison with indices $3,6,9$ in Section 1. This bound suffices against every four involving just that one negative. Indeed, after the last stage this follows from Section 2. Within that stage all positive labels visited after index 3 belong to other leaves, since this is the last index of the special positive visit. When the first positive term of a putative progression starting at $-x$ is one of those labels, the split is exterior and saturation applies just as in [Section 5 of the paired proof](finite.md#5-realizing-every-finite-addition-at-a-late-cut). Here $-x$ was already old at the start of this last request because each vertex is requested at least twice. A four ending at $-x$ would require a decreasing triple of $P$.

Moreover every positive label through $2x$ precedes position $c_x$. For a nonroot vertex the **creation** stage already included a positive site larger than $x$, so all positive cutoffs at its first request exceed $4x$. For the root the initial lower bound suffices. Also $c_x$ tends to infinity since distinct vertices have distinct last requests.

Distinct magnitudes grow by a factor exceeding four in creation order, so no three vertex labels are in arithmetic progression. For two of them, $-x,-z$ with $x<z$, the only possible mixed four, up to reversal, is
$$
                  a=2z-3x,\quad b=z-2x,\quad -x,\quad -z .
$$
The reversal is impossible since $a\le2z$ precedes insertion of $-z$. If we insert $-x$ after $s_x\ge c_x$ nonnegative sites, the displayed four forces $-z$ to precede $-x$ whenever $p(a)<p(b)\le s_x$ and both are selected.

For each $-x\in F$ require a **finite witness** consisting of a finite $D\subseteq F$ containing $-x$ and integers $s_y\ge c_y$ for all $-y\in D$, subject to
$$
  -y\in D,\quad -z\in F,\quad z>y,\quad p(2z-3y)<p(z-2y)\le s_y
       \quad\Longrightarrow\quad -z\in D,\quad s_z\le s_y .       \tag{2}
$$
This criterion is necessary. Take all the negative entries up to and including $-x$ in an actual listing, with their actual insertion cuts. Each forced predecessor is also in this prefix.

For sufficiency let $s_x^*$ be the least assigned cut for $-x$ among all such witnesses containing it. If (2) is triggered at this cut, a minimizing witness also serves for $-z$, so $s_z^*\le s_x^*$. Insert at these cuts, placing larger magnitudes earlier on ties. Only finitely many insertions precede any fixed positive position by the lower bounds $c_x$. Every forced comparison holds, and the preceding case analysis proves avoidance.

For given $D$ and cuts, the witness condition involves only finitely many membership decisions. Indeed $z-2y$ must be among the first $s_y$ entries for (2) to apply. Thus for each vertex the alternative of being absent or having a witness is open. Intersecting over the vertices proves the $G_\delta$ assertion. On the closed subspace of subsets of $Y$, Section 4 identifies the family with the sets having infinite complement in $Y$. This family is comeagre, since the cofinite sets are countable. Each closed subset of the family has empty interior since the cofinite sets are dense. The Baire category theorem excludes an $F_\sigma$ representation, also in the full vertex space.


In fact the minimizing rule chooses a listing **continuously** on this space of addable subsets. For a given bound $m$, the condition of a witness for $-x$ assigning it a cut at most $m$ is both open and closed. Drop from the witness all entries with cut greater than $m$. No obligation for a retained entry is lost by (2). There are only finitely many remaining possible entries since $c_y\le m$, and only finitely many assignments. Each condition depends on finitely many membership decisions. This determines all insertions through any bounded cut, hence any fixed finite prefix of the output listing, from finitely many input bits.

## 6. An antichain can suffice

The absence of a path in the chosen subset is insufficient. Let $-r_0$ be the root and $-r_k$ the first child of $-r_{k-1}$. Let $A_k$ consist of the **other** children of $-r_{k-1}$, so $|A_k|=k$ for $k\ge1$. No member of $A=\bigcup_{k\ge1} A_k$ is an ancestor of another. For every $F\subseteq A$,
$$
          F\ \text{is addable}\quad\Longleftrightarrow\quad
          F\cap A_k=\varnothing\ \text{for infinitely many }k .
$$

Indeed fix $-x\in A_k$ and $-z\in A_{k+1}$. At the split of $-r_k$ and $-x$, the former lies in $B$ and the latter in $E$. In the visit creating $-r_k$ they have indices $-1$ and a negative even number respectively, by the strictly increasing powers of two. At the stage creating $-z$ we have $z=r_k+q$ with $q>8U$ and $U\ge x,r_k$, where $U$ bounds all earlier magnitudes listed on either side. Thus $a=2z-3x$ and $b=z-2x$ are new in the sense of not having been listed earlier. At the indicated split $a$ lies in $E$ with $-x$, and $b$ lies in $B$ with $-z$. The split is exterior, and the positive cutoff throughout $E$ exceeds $4(4q-r_k)$ since the requested leaf is in $B$. Thus $a$ is listed in this stage before $b$, which appears at latest in the next stage. This is before $c_x$, since $-r_k$ is processed before $-x$ and $-x$ has at least two requests. Equation (2) forces $-z$ before $-x$ when both are added. Meeting every sufficiently late level would force an infinite descending chain.

Conversely, when level $k+1$ is missed use the cut after processing all vertices at depth $k$. Apply the separated-block argument of Section 4 with $T$ the largest magnitude of any vertex through level $k$ and $U$ the largest listed magnitude through this cut. The entire level $k$ was created before processing it, so all nonnegative sites through $2T$ have been covered. Every vertex at depth at least $k+2$ is created later and has magnitude greater than $8U$. Using the cuts for infinitely many missed levels therefore works as claimed. In particular, even restricting the independent selection to this antichain, almost surely only finitely many levels are missed for any fixed $p>0$, by summability of $(1-p)^k$.

[Finite checks](tree_checks.py) test the special comparisons, interleavings, a finite projection of the tree and the minimizing witness rule. [Output](tree_checks.txt). They are separate from the proofs.
