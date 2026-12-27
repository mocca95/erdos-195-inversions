# An order of density one with no possible single insertion

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

A listing is a one-sided enumeration without repetitions. We forbid arithmetic progressions of four terms in occurrence order, with nonzero step of either sign. An extension keeps all comparisons of the old labels.

**Theorem.** Let $e(n)>0$ be nonincreasing with limit zero, let $F(n)=ne(n)$ be nondecreasing and suppose $\sum e(n)/n$ diverges. There is an infinite set $D$ of strictly negative integers such that
$$
      \sup_{I\text{ of }n\text{ consecutive integers}} |D\cap I|=o(F(n)).
$$
There is a four-free listing of $V=\mathbb Z\setminus D$ with the following property.

For **each** $y\in D$ and each $M\ge1$ there are arbitrarily large positive multiples $t$ of $M$ with all six sites below strictly positive and
$$
         y+9t\prec y+6t\prec y+3t\prec y+5t\prec y+10t\prec y+15t.       \tag{1}
$$

Consequently **every missing integer is individually impossible to insert** even into the restriction to $\mathbb N_0$. We allow any cut of the total order when testing an insertion, including after all old labels. Indeed the progressions of steps $-3t$ ending at $y$ and $5t$ starting at $y$ would require $y\prec y+3t\prec y+5t\prec y$ to avoid both. Infinitely many such witnesses in any prescribed residue class of $y$ can be chosen disjoint outside $y$. Even arbitrary changes to finitely many old labels do not suffice.

In particular, for the resulting permutation of $\mathbb N_0$, the negative integers individually addable without a four are **exactly** the negatives outside $D$, and all of those can be added simultaneously in a listing. The same six sites obstruct any total extension adding any of the others. This is maximality of the particular order under extension. It does not assert maximality of the underlying set under arbitrary reordering.

**Prescribing the missing labels up to a sparse error.** More generally, given any set $J$ of strictly negative integers, one may require $J\subseteq D$ and the same bound on $(D\setminus J)\cap I$ in place of $D\cap I$. Every member of $D$, including all of $J$, still satisfies (1). In this variant density one is not asserted. For example, taking $J$ of any chosen natural density on the negative ray realizes the complementary density for the simultaneously addable negatives.

[Prizmic](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf) proved existence of a four-free listing on a set of density one. The two visits below adapt his method. We combine the [construction with variable depths](README.md) with the [six-site argument on a ray](ray.md). Here the set and order are chosen together. We do not know whether $D$ can be empty in a four-free listing.

## 1. Choosing the missing set while constructing the listing

Use Sections 1–3 of [the construction](README.md), including the dyadic tree, the two names $B,E$ for the children of a node, saturation, the numbers $T_j$ and the rule for partitioning a subtree. Stages of signs $+,-$ alternate, starting with $+$. Count zero as positive for the stage rules. Each ordinary fresh leaf has cutoff $K=3T_j$ and the ordinary bound on the reciprocal of its modulus from Section 1. Keep the procedure for isolating previously reserved labels. There will also be one special leaf in each positive stage. We detail the changes.

Start by declaring $-1$ missing, together with all of $J$ in the more general variant. A declaration is permanent and only negative labels are ever declared missing. Schedule the positive stages to address each pair $(y,M)$, where $y$ has been declared missing and $M$ is positive, infinitely often. For example, scan a sequence repeating every pair with negative first coordinate infinitely often, substituting $(-1,1)$ for a request whose first coordinate has not yet been declared missing. The final set of declared labels is $D$.

At each stage use the finite reserve $R$ of retained labels. As in the original construction it includes every listed label. In a positive stage let $(y,M)$ be its request. Choose the starting depth $L$ as there, large enough also that $2^L$ exceeds twice the greatest magnitude in $R$ plus $|y|+1$, taking an empty maximum to be zero. In particular the starting class of $y$ misses $R$. Fix unspecified preferences above depth $L$. Traverse the depth-$L$ classes in order of increasing cutoff, with the less preferred child first for the stage sign. All cutoffs of a new stage exceed five times every earlier cutoff, all magnitudes in $R$ and the stage number.

* For each ordinary fresh leaf $C$ declare missing all negatives of $C$ with magnitudes in $(K,5K]$. These are contained in the set $D_j$ of Section 1 of the construction. There are no declarations for isolated leaves.
* At the depth-$L$ class of the positive request, choose a power $q$ of two strictly larger than $2^L$. Follow the path to $y$ down to modulus $q$, taking the child containing $y$ as $B$ each time. This is the first leaf of this subtree in cutoff order. It is the special leaf. Set
$$
            t=qM,\qquad K=y+q(10M-1).
$$
Take $q$ so large that $K$ exceeds 32 times every preceding cutoff and meets the stage lower bounds. In the special leaf declare missing **all** negatives of magnitude at most $5K$. These are $y$ itself and possibly labels $y-iq$ with positive $i\le50M$. They miss $R$. Additional size requirements on $q$ are given in Section 3.
* Resume the ordinary construction in the finitely many sibling subtrees along this path, in traversal order. Skip enough indices so that subsequent cutoffs exceed $32K$. Any tail works for each partition by Section 1 of the construction.

Append only retained labels, always listing all available new labels of the stage sign up to the cutoff in each leaf. Use the original orders, including the two groups in a negative stage inside each preceding ordinary fresh positive leaf. In the special leaf use the two groups of [the ray proof](ray.md#2-a-stage), with $u=M$ and $n=(x-y)/q-5M$ for the label $x$. Namely list $[1,5M-1]$ in $B$ order, then $[-(5M-1),0]$ in $E$ order in that coordinate. Choose $B$ toward local zero on the path needed there, including the two nodes specified in that proof. There is **no** two-group replacement on the next negative visit inside the special leaf.

Retain in $R$ the listed labels and all retained labels of every ordinary fresh $W_j$ as in Section 2 of the construction. Retain also the six positive sites of (1). The latter are of magnitude at most $5K$ for their special leaf. Reservations are made after the declarations for that stage, excluding all missing labels. The ordinary declarations at later stages are beyond the reserve by the cutoff rule. Later special declarations miss it by the depth choice. Thus nothing listed or reserved can ever be lost. We can reason about the listing on the final $V$ throughout. Every element of $V$ is reached since the minimum cutoffs tend to infinity for each sign.

## 2. Avoidance and the six comparisons

Fix any arithmetic progression $a,b,c,d$ in $V$ with nonzero step. At its split the labels alternate between the two children. As in Section 3 of [the construction](README.md#3-verification-at-one-node), maintain the following two assertions from the **end** of the first stage at which this node is interior to the partition, meaning strictly above its leaves. Until that stage we need only the first assertion. In particular we do not require the second assertion immediately after an ordinary fresh positive visit at a split inside that leaf.

1. if $a,b,c$ have appeared in order, then $d$ precedes $c$,
2. if $a,b$ have appeared in order and $c,d$ are both unlisted and of one sign, then $b$ belongs to the child preferred by that sign ($E$ for positive, $B$ for negative).

For an ordinary fresh leaf the only exception used in that proof would require a member of $V$ with $-5K\le d<-K$ in this leaf. All such labels were excluded. The initialization with isolated leaves, and the proof with two negative groups following an ordinary fresh positive leaf, apply unchanged to values in $V$. At nodes strictly above the special leaf the new order between children is unchanged. Saturation holds because of the same cutoff separation. Every bound requiring a site to be present concerns a member of $V$.

For clarity, the one new initialization is at a split inside the special leaf. It has no old labels. At the end of this positive stage both assertions already hold. For four nonnegative labels this follows from [the two-group verification](ray.md#3-checking-the-invariants) in the local coordinate, since the nonnegative part of this leaf starts at $y+q$ and the cutoff includes exactly the first $10M-1$ such labels. If $a,b,c$ have appeared and $d<0$, then $|d|=|2c-b|\le 2K$, which is excluded. If $a,b$ have appeared and $c,d$ are negative then $|c|=|2b-a|\le 2K$, likewise excluded. These exhaust the additional cases. Thus ordered triples in the special leaf are harmless even before the split becomes interior to the partition.

At the next stage every split separating two previously listed labels is interior by separation of the reserve. If a node is still not interior, at most one label has appeared in it before that next stage. Use the initialization for the leaf immediately preceding its own first interior stage when that time comes. If at most one label has appeared there before its first interior stage then both assertions are vacuous at initialization. Hence the ordinary induction applies thereafter, including on the next negative visit at splits inside the special leaf that have become interior. This proves avoidance.

The first four sites of (1) are in the special leaf in the prescribed order, with coordinates $4M,M,-2M,0$. The last two have coordinates $5M,10M$, beyond the cutoff. Their split was fixed when choosing the two groups. They are reserved and appear at the next **positive** stage, when their split is interior and the $E$ child comes first, giving precisely the required order. This proves (1).

## 3. Uniform sparsity

The ordinary declarations are covered by the original Section 1 estimate $o(F(n))$ since skipping indices does not affect that upper bound. Number the special leaves by $i=1,2,\ldots$ in order of creation. Put $H_i=\sum_{j\le i}50M_j$ using the requested moduli. Take $q_i$ large enough also that
$$
      F(q_i/2)\ge iH_i
$$
and that $q_i$ exceeds four times each of $|y|$, every earlier modulus $q_j$ and the magnitudes of all earlier special additions outside $J$. Here take $J$ empty for the main theorem. This is possible since $F$ is unbounded, and is done at the visit to the special subtree before processing its siblings.

We count only labels outside $J$. Each **new** special declaration has magnitude at least $q_i$ because $y$ was already missing. It is at distance at least $q_i$ from every other new declaration at this leaf and at least $q_i/2$ from all earlier special declarations. For an interval of $n$ consecutive integers take the last $i$ with $q_i/2\le n$. Up to this index there are at most $H_i\le F(n)/i$ special additions. Among all later indices together the interval meets at most one new label by separation. Since $i\to\infty$ with $n$, this proves the required little-oh bound, including the single initial label. After each special visit $y-q_i$ belongs to $D$ by the choice of $K$ and $q_i$, regardless of whether it was already missing. Its magnitude exceeds $q_i$, so $D$ is infinite.

[Finite tests](ray_checks.py) include the two groups, the comparisons of the following positive visit and the exclusion of mixed signs in the special leaf. The infinite construction and the estimates above do not use numerical evidence.
