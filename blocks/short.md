# A three-interval obstruction with fixed binary preferences

**Tony Montero Canete · 27 December 2026 · Computer-assisted partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

The [18-row table](relocation.md) works with arbitrary choices at binary nodes and uses some comparisons among far negative labels. With one particular choice of the preferences it is possible to drop **all** comparisons involving those labels.

**Finite theorem.** Prescribe the relative order on $[-10,180]$ by concatenating three groups

* $[0,30]$, bit one first,
* $[-10,-1]$, bit zero first,
* $[31,180]$, bit zero first.

Compare by the **least significant differing bit** within each group. Thus at a split where $2^h$ exactly divides the difference, the bit of $x$ is $\lfloor x/2^h\rfloor\bmod 2$, also for negative $x$. Every total order of $[-152,180]$ extending these comparisons has a four-term progression in occurrence order with nonzero step of either sign. The $142$ additional negative labels can be put anywhere.

## Certificate proof

Run the following command at the repository root with Python 3.10+ and assertions enabled.

~~~sh
python3 -B blocks/check_short.py
~~~

[Checker](check_short.py) · [Axioms](short.core) · [Proof](short.trim) · [Output](short_checks.txt)

Number the pairs $x<y$ in the auxiliary interval $[-180,180]$ starting at one, by increasing $y$ and then increasing $x$. The positive literal says $x\prec y$ and its negative says $y\prec x$. Each line of integers terminating in zero is a disjunction, omitting the terminating zero. An empty line of literals, written as a single zero, means false.

Assume an avoiding extension on $[-152,180]$. The checker verifies that every initial clause has support inside this shorter interval. Any unused comparison variables outside that interval can be assigned arbitrarily. Each of the 3,266 initial clauses holds. The checker verifies this directly by enumerating every permutation of the at most four labels of the clause. It skips orders violating the prescribed comparisons or forming an ordered four on those labels. In every remaining order some literal must be true. There is no need to assume that the clauses fully encode total orders.

Each of the 71 further clauses is verified by reverse unit propagation. Assume its literals all false. Starting with that assumption and all known unit clauses, whenever all but one literal of a clause are false, force the remaining literal. Each step is necessary in any satisfying assignment. The checker reaches a contradiction for each line, so the line follows from the preceding ones. The final line is the empty clause, proving the theorem. The discovery used CaDiCaL and drat-trim. Neither is needed to verify the result.

## Transfer

Take a positive fresh leaf $C=r+q\mathbb Z$ as in [Section 2 of the reinsertion proof](relocation.md#2-placing-the-indices-in-a-fresh-leaf), with $0\le r<q$, cutoff $K$ and $H=K/q\ge2^{24}$. Omit the last leaf in cutoff order as there. Use the permissible designation $B$ towards bit one in the quotient $(x-r)/q$ at each split inside the leaf. The earlier order on the retained labels is the one in [the construction](README.md) with $D$ deleted.

Map $n$ to $x+tn$, with $x=r+qw$ and $t=qv$, where
$$
      0.001K<x<0.002K,\qquad 0.0325K<t<0.0328K,\qquad
      (w,v)\equiv(0,1)\pmod{512}.
$$
Each parameter has at least a constant times $H$ choices. The first group maps into $(0,K)$, the second into $(-K/3,0)$ and the third into $(K,6K)$. Thus they are present in the stated three visits, in the order $B,E,E$. The reserve separates their splits since every residue modulo $512$ in the quotient occurs in $C\cap[-5K,K]$. The displayed congruences preserve every comparison required within a group since no two distinct indices in a group differ by a multiple of $512$.

All the free indices $-152,\ldots,-11$ map into $(-5K,-K/3)$ since $0.001-152(0.0328)>-5$ and $0.002-11(0.0325)<-1/3$. Thus the only additional labels needed are in the deleted window itself.

It follows that any order of $C\cap[-5K,6K]$ respecting both the internal orders of these three regions and their stated group order (first, second, third) has at least a constant times $H^2$ ordered fours. Indeed the images of two distinct indices determine the map, so a four can arise from at most $333\cdot332$ choices of preimages of its first two labels. This argument imposes no constraints on labels below $-K/3$. It does require the specified preferences. A trial allowing choices to vary at deeper nodes did not settle the analogous question for general preferences.
