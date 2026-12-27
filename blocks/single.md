# Negative labels that cannot even be inserted individually

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Consider the specific density-one orders of [M. V. Prizmic, 22 December 2026](https://www.alphaxiv.org/abs/2612.erdos-195-density-one.pdf) obtained with the powers of 100 of Section 5.1 and the procedure of Section 5.3, Table 2. Use all the notation and conventions of [the application to these orders](relocation.md#4-the-explicit-density-one-construction-of-prizmic). We show a stronger obstruction for these orders using just **two** progressions per missing label. The smaller first group of negatives in our [other construction](README.md) is one reason to retain the separate 18-row proof.

**Theorem.** In any sufficiently late positive stage take any of its classes $C$ modulo $q=2^n$ and its cutoff $K=100^J$. All labels in
$$
                          C\cap[-2K,-K)
$$
are missing. With at most $O(1+\log(K/q))$ exceptions, each one **by itself** creates an ordered four wherever it is inserted, even in a total order with no requirement on order type. The implicit constant is absolute and the conclusion allows all choices of the child preferences.

This concerns the first part of the window, in the specified classes at positive stages. There is no claim about all of Prizmic's missing labels or about every order of his set. A related result of [Ledesma Márquez](https://github.com/AbrahamCete/erdos-195-lean/blob/a5c9023399edfbafa54a6162ae64ccf6c2a9e1b6/Erdos195/ArmSharp.lean) gives a sharp threshold for a negative interval between two positive visits with a parity preference on the last visit, assuming all labels of a larger finite interval are available. Here only one missing label need be restored, and we count those labels separately.

## Proof

Write $E$ for the child preferred in subsequent positive visits, $B$ for the other. The comparisons used below are those in [Section 4 of the preceding note](relocation.md#4-the-explicit-density-one-construction-of-prizmic). In $C$ the newly listed positives through $K$ follow $B$ first at their splits. The negatives in the next visit's first group of magnitudes through $K$ follow $E$ first. The positives of the next positive visit above $K$ and through $5K$ also follow $E$ first. Each group precedes the next. We will use only sites of magnitude above $q$, hence larger than the preceding maximum, since $n$ is at least that maximum plus the stage number.

Let $y=-s$ be one of the indicated labels. It is missing since $J$ gives the deleted window at $K$ on the whole class $C$. Complete any preferences still unspecified after the positive stage arbitrarily for the purpose of counting paths. Every stop used to force a four will involve only fixed preferences. Starting at $C$, follow the path to $y$ and stop the first time $y$ belongs to an $E$ child. Write $Q=2^h q$ for the modulus of that parent. For now suppose such a stop occurs and
$$
                 s-K>4096Q,\qquad 2K-s>4096Q.                     \tag{1}
$$
In particular all splits used in this parent and its two children have already been fixed by the positive visit, since $K$ is much larger than $4Q$ and all nonnegatives in $C$ through $K$ are listed. Both visits that follow retain those preferences.

We choose positive odd multiples $p,r$ of $Q$ and set
$$
      a=y+3p,\quad b=y+2p,\quad c=y+p,\qquad
      e=y+r,\quad f=y+2r,\quad g=y+3r .
$$
We will force
$$
                         a\prec b\prec c\prec e\prec f\prec g.      \tag{2}
$$
Indeed $a,b,c,y$ and $y,e,f,g$ are progressions. Avoiding the first requires $y\prec c$ and avoiding the second requires $e\prec y$, contradicting (2).

Choose $p$ in
$$
             s/2+(2K-s)/12 < p < s/2+(2K-s)/6 .
$$
Then $q<b<a<K$ and $K/3<|c|<K$, with $c<0$. Such $c$ is present because the preceding deleted window ends at $4K/100$. We can choose either odd residue of $p/Q$ modulo four, since the interval has length $(2K-s)/12>4Q$. Both put $c$ in $B$ in the parent and we choose the one putting it in the $E$ child within that $B$. The same split in the parent puts $a$ in $B$ and $b$ in $E$, so $a\prec b$.

Put $L=s-K$ and choose $z=-e=s-r$ in $(L/32,3L/8)$ avoiding every deleted magnitude band $(100^j,4\cdot100^j]$. This interval of ratio 12 can meet at most one band since the ratio from one band's upper end to the next lower end is 25. There is a free open subinterval of length at least $L/64$. Indeed if both outside pieces had lengths less than $L/64$, the band would extend from below $3L/64$ to above $23L/64$, impossible for ratio four. By (1) the subinterval is longer than $4Q$. Hence we can arrange the odd residue of $r/Q$ modulo four opposite to the one chosen for $p/Q$. This puts $e$ in the $B$ child within the parent's $B$, giving $c\prec e$ in the first negative group. Here $q<z<K$ and
$$
                     K<f=s-2z<g=2s-3z<5K.
$$
Since $f$ belongs to $E$ and $g$ to $B$ in the parent, we have $f\prec g$. This proves (2). The proof imposes no placement restriction on $y$.

It remains to count labels omitted by (1). At each depth $h$ there is just one possible parent for a first stop, reached by following $B$ each time. The labels stopping there occupy one class modulo $2Q$. When $Q\le K$ the two boundary intervals of length $4096Q$ therefore lose at most $4098$ labels in total. There are at most $1+\log_2(K/q)$ such depths. All remaining paths lie in one class of modulus greater than $K$, accounting for at most one more label. This proves the theorem.

In particular, in every fixed residue class, the set of individually impossible insertions has divergent sum of reciprocal magnitudes. Indeed for a modulus $2^\ell u$ with $u$ odd, each sufficiently late positive stage has $q/2^\ell$ compatible classes. In each, at least $K/(2qu)$ labels remain after the logarithmic loss for sufficiently large $K/q$, by the Chinese remainder theorem. Each contributes at least $1/(2K)$. These windows are disjoint across the classes and the stages, so summing over positive stages proves divergence.

[Checks](single_checks.py) test the two progressions, residue choices, avoidance of the geometric bands and the count of possible losses. See [the output](single_checks.txt).
