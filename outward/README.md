# Many outward triples at the first half-filled dyadic window

**Tony Montero Canete · 27 December 2026 · Partial result on [Erdős problem 195](https://erdosproblemaday.com/problem/195)**

Let $p$ be the position function of a one-sided listing of the positive integers, with every label present exactly once. For a fixed integer $M\ge1$ put
$$
 I(a,h)=\{a+2^h j:0\le j<M\},\qquad h\ge0,\quad 1\le a\le 2^h .
$$
Call $I(a,h+1)$ and $I(a+2^h,h+1)$ the two children of $I(a,h)$. Each child contains $M$ labels. Its initial half in numerical order, up to rounding, is one of the two parity classes of the parent in progression coordinates.

For any such window $I$, use coordinates $1,\ldots,M$ in numerical order and restrict the listing to its labels. Let $A(I)$ count the three-term arithmetic progressions occurring in order with **positive** step and $B(I)$ the four-term arithmetic progressions occurring in order with **negative** step. The indices in the listing need only increase.

**Theorem.** There are absolute constants $c,\eta>0$ and $M_0$ with the following property, for every listing and every $M\ge M_0$. Stop at the first time at which some window contains $\lceil M/2\rceil$ visited labels. Choose any such window. Among that window and its two children there is a window $I$ with
$$
                        A(I)+B(I)\ge c M^2 .
$$
One may count only progressions of step magnitude at least $\eta M$ in the coordinates of $I$. The counts use the entire induced order, including arrivals after the stopping time.

In particular, suppose a one-sided listing of $\mathbb Z$ has no ordered four-term arithmetic progression of either sign. On each ray the theorem gives quadratically many triples pointing outwards in one of these three windows, for **every** sufficiently large prescribed length. More generally one can first restrict the listing to $u+vn$ for $n\ge1$ and any integers $u,v$ with $v\ne0$, using n as the numerical coordinate. The induced listing still has finite pasts and contains every label of that ray. The window and the step $2^h$ in the theorem can vary with M.

Here is the finite statement used in the proof. In an order of $[N]=\{1,\ldots,N\}$ define A and B as above. A cut is an initial segment in occurrence order.

**Cut lemma.** Along any sequence of orders with $N\to\infty$ and $A+B=o(N^2)$, for every fixed $q=2^j$ each cut differs on at most
$$
                           \frac{N}{2q}+o(N)
$$
labels from a union of terminal intervals in numerical order, one in each class modulo q. Empty and full intervals are allowed. The error is uniform over the cuts for each fixed j. Moreover, for any two fixed positive-length subintervals of $(0,1)$, the first wholly to the left of the second, the cut density on the first in coordinates $n/N$ is at most that on the second plus $o(1)$.

We prove the cut lemma in Sections 1–6. Sections 1–4 show that early labels become more frequent towards the right in a limiting representation. To distinguish the two parities we will also need to know that at almost every spatial position the limiting ranks have no atoms.

## 1. Two words across a cut

Write E for the early part and F for the late part. A progression of 52 sites in positive numerical direction bearing either word
$$
                          E^{50}FF,\qquad EE F^{50}                  \tag{1}
$$
must contain an increasing triple or a decreasing four in occurrence order.

For the first word put the two F sites at coordinates 0,1. In the absence of an increasing triple, $-u$ precedes $-(2u+i)$ for $i=0,1$ whenever $u\ge2$ and $2u+i\le50$. The alternative gives the triple $-(2u+i),-u,i$. Take the reversed temporal order on these sites in coordinates $u\in[2,50]$. Both $2u$ and $2u+1$ now precede u whenever present. The finite theorem in [Two consecutive anchors](../walk.tex), verified by [the certificate checker](../certify.py) using [two.rup](../two.rup), gives an ordered four of one sign. Simultaneous reversal of labels and time preserves the sign of a progression in occurrence order. Thus an increasing triple or decreasing four exists in the original coordinates. The second word follows from simultaneous reversal as well, interchanging E and F. Each triple or four is in at most a bounded number of 52-term progressions by specifying two of its sites. Hence each word count is $o(N^2)$.

We need a real-variable observation. If a measurable two-colouring E,F of $(0,1)$ has a positive measure of pairs $s<t$ with $s\in E$, $t\in F$, then at least one word in (1) occurs for a set of starts and positive steps of positive two-dimensional measure. Here only the colours are involved.

Choose a separating point with E of positive measure to the left and F of positive measure to the right, possible by taking a countable union over rational separators. Let S be the closed support of Lebesgue measure restricted to E, relative to $(0,1)$. Suppose S contains an open subinterval on the left. Take a component $(a,b)$ of its interior which meets that side. Every open subinterval of $(a,b)$ has positive E measure. If F has positive measure inside $(a,b)$, choose two distinct density points of F inside it so close that the preceding 50 sites of their progression all lie in $(a,b)$. This is possible by first restricting to a compact interior interval of positive F measure. Otherwise $b<1$, since there is F mass to the right of the separator. There is F mass arbitrarily close on the right of b, since otherwise S would extend past b as an interval. Choose the farther of two F density points on the right at distance less than $(b-a)/100$ from b and the nearer one at less than a third of that distance. The preceding 50 sites again lie in $(a,b)$.

The two F sites may be chosen independently in small disjoint neighbourhoods of the density points, giving positive area of parameters and keeping the earlier sites inside $(a,b)$. Impose E at those sites one at a time. At each step the available one-dimensional measure of directions as a function of the new site's position w is continuous. Indeed write all already imposed restrictions as bounded indicators $g_i(w+c_i d)$ with nonzero integer $c_i$, including the neighbourhood restrictions in the two F indicators. Restrict d to a fixed bounded positive interval. Translation continuity in $L^1(\mathbb R)$ for the zero-extended indicators and telescoping give continuity of the integral of the product in d as w varies. This integral is positive somewhere by the positive area so far, hence on an open subinterval of $(a,b)$. Full E support there keeps the area positive. This produces the first word. If S contains no open subinterval on the left, F has full support throughout that side. Choose two density points of E so close together inside that side that the following 50 sites stay there. This is possible by restricting first to a compact interior subinterval with positive E measure. Impose F at those sites one at a time by the same continuity argument. This gives the second word.

## 2. Approximation by linear phases

Let $f=1_E$ on $[N]$, $h=1_F$, and use
$$
  \|u\|_{\rm F}=\sup_\xi\left|N^{-1}\sum_{n\le N}u(n)e(\xi n)\right|,
  \qquad e(x)=\exp(2\pi i x).
$$
For each $\tau>0$ there is a real trigonometric polynomial g with $0\le g\le1$ on all integers, at most $K(\tau)$ terms and coefficient mass at most $K(\tau)$, such that $\|h-g\|_{\rm F}\le\tau$. Start with zero. When the current Fourier error exceeds $\tau/4$, add the real part of a character times its best complex coefficient for the current residual and clip the result to $[0,1]$. The mean squared error decreases by at least $(\tau/4)^2$. Indeed complex projection gives that decrease, and taking real parts and clipping can only improve the distance to h. The coefficient has modulus at most one. After boundedly many steps the clipped expression is a continuous function of boundedly many circle variables and coefficients of modulus at most one. Uniformly approximate it by a real trigonometric polynomial in those circle variables with bounds depending only on $\tau$, by uniform continuity, compactness of the coefficient parameters and trigonometric approximation. A small affine rescaling puts the polynomial in $[0,1]$ everywhere. Small enough approximation error preserves the target Fourier bound.

For $1\le x<y$ with $z=2y-x\le N$, call the pair eligible if $x,y\in E$ and $p(x)<p(y)$. We have
$$
  \sum_{\rm eligible}g(z) \le A + O((1/J+J^2\tau)N^2+JN)           \tag{2}
$$
for any fixed positive integer J. Divide E into J consecutive temporal bins as equally as possible and the numerical interval into J consecutive spatial bins in the same way. Discard pairs sharing a bin of either kind for a total error $O(N^2/J+JN)$. For different bins in the required orders, the sum with h counts increasing triples. For the substitution of g for h take two site sets X,Y, each an intersection of a temporal and a spatial bin. The absolute error is at most $\tau N\sqrt{|X||Y|}$. This follows by Fourier inversion of the zero-extended $g-h$ at $2y-x$ on the circle, and Cauchy–Schwarz and Parseval on the other two transforms. In particular doubling the frequency preserves circle measure. Summing the square-root factors gives at most $J^2N$, since the at most $J^2$ individual site sets are disjoint. This proves (2).

Fix $0<\epsilon<1$. If $\{x\in E:g(x)\ge\epsilon\}$ has size $\ge\epsilon N$, it contains $\gg_\epsilon N^2$ five-term progressions of positive step by the counting form of [Szemerédi's theorem, Green and Tao, Theorem 6.1](https://arxiv.org/pdf/1002.2028#page=39). Zero steps cost at most N and reversal exchanges the two directions. Apart from at most B progressions, some adjacent pair among the first four terms occurs in increasing order. That pair is eligible, and its next term has $g\ge\epsilon$. Each such pair accounts for at most three progressions. This contradicts (2) for J sufficiently large, $\tau$ sufficiently small after J, and N large. Hence $N^{-1}\sum_E g\le2\epsilon$. The mean of g differs from that of h by at most $\tau$, so $N^{-1}\sum |g-h|\le4\epsilon+\tau$. We have proved approximation in mean to every fixed accuracy by boundedly many linear phases, also for f by taking complements.

## 3. Simultaneous limiting representation

Write $R_N(n)$ for the position of label n divided by N. For every rational $b\in[0,1]$ and a countable set of accuracies tending to zero, collect the frequencies of all the approximations to $1_{R_N\le b}$, padding with zero coefficients when needed. Use arbitrary bounded placeholders on the finitely many initial exceptions for each choice. Include the frequencies $1/2^j$ for all fixed j. Write the resulting vector as $\xi_N\in(\mathbb R/\mathbb Z)^{\mathbb N}$. Extract convergence of all the coefficients. For every finitely supported integer vector k also extract convergence in the extended real line of $N\langle k\cdot\xi_N\rangle$ where the brackets denote the signed representative in $[-1/2,1/2)$. These extractions are countable.

The vectors giving finite limits form a subgroup H, and these limits define an additive map on H, since the representatives tend to zero there. Extend this map to a linear functional over the rationals on all finitely supported rational vectors by extending a rational basis of the span of H. Denote its coordinate values by $\beta$. Write $\lambda_N=\xi_N-\beta/N$. The correction vanishes in every coordinate of fixed dyadic frequency, since an integer multiple of that coordinate is identically zero modulo one.

Let G be the common annihilator of H in the countable product torus, with Haar probability measure. Then $Z_N(n)=(n/N,n\lambda_N)$ converges in law on uniform $n\in[N]$ to Lebesgue measure times Haar on G. For k in H the character is $1+o(1)$ uniformly, for k outside H it has sum $o(N)$ on every subinterval by the geometric series. The character k outside H is nontrivial on G, since its nonzero class in the quotient by H can be separated by a homomorphism to the circle. Indeed map the cyclic group generated by that class nontrivially to the circle, then extend the homomorphism one generator at a time. If the new generator has a least positive multiple in the existing subgroup, take a root of the prescribed value for that multiple. Otherwise its value is arbitrary. Character tests suffice by uniform approximation. In particular the dyadic coordinates of G give precisely the residue classes, each of the expected mass.

Likewise, for progressions $a+jd$ of any fixed length at least two, with positive d and all terms in $[N]$, the joint data converge with normalization $N^{-2}$ to
$$
               (t+jv, x+jy)
$$
with Lebesgue measure on the admissible real domain $v>0$, $0<t+jv<1$ at every site, and x,y independent Haar on G. Apply the single-variable sums separately on rectangles in $(a/N,d/N)$ and then approximate the boundary.

There are measurable indicators $u_b(t,x)$ on $[0,1]\times G$ representing the limiting cuts. Indeed each approximant to the cut becomes a fixed continuous test of $Z_N$, up to uniformly vanishing error by coefficient convergence, since the drift is accounted for by $\beta n/N$. For each b these tests are Cauchy in limiting $L^1$ by the single-site law. Their limit is binary almost everywhere, since their mean distances from $\{0,1\}$ tend to zero. For any prescribed word of fixed length, even using different rational cuts at different sites, its normalized count tends to the corresponding integral using the limiting indicators and complements on the above progression domain. Replace the site functions first by continuous approximants with values in $[0,1]$ (clip the continuous tests if necessary). Each site marginal is dominated by the single-site measure with bounded density in the limit, and the discrete count has the same bound by fixing the site and summing over at most N directions. Thus the total approximation error tends to zero as the accuracies improve.

The indicators are nested in b almost everywhere, since the finite cuts are nested and the approximation is in mean. Each has mean b. Thus there is a uniform random variable $R(t,x)$ on the product space with $u_b=1_{R\le b}$ almost everywhere, simultaneously for rational b. One may take the infimum of b for which the bit is one. Equality at a rational threshold has zero measure by continuity of the marginal distribution. The joint laws of the ranks, the spatial coordinate and each fixed list of dyadic residues converge by rational subdivision of the rank coordinate.

## 4. Monotonicity in the spatial coordinate

For each rational cut and each word in (1), the vanishing count in Section 1 implies that for almost every admissible t,v,
$$
     \int_G \prod_{j=0}^{51} g_j(t+jv,x+jy)\,dx=0
                         \qquad\text{for all }y\in G ,
$$
where $g_j$ is the appropriate cut indicator or its complement. Indeed the integral vanishes for almost all y by Fubini, and is continuous in y by translation continuity in $L^1(G)$ at each of the finitely many sites and telescoping. Set $y=0$. The real-variable observation of Section 1 gives that $u_b(t,x)$ is nondecreasing in t up to null sets for almost every fixed x. Otherwise there is a positive measure of early-before-late pairs, hence a positive measure of parameters giving one of the words. Equivalently a set with zero measure of such pairs is a terminal interval up to null sets, by testing all rational separators. Thus $R(\cdot,x)$ is almost everywhere equal to a nonincreasing function for almost every x.

Similarly apply the same continuity argument with four sites and four strictly descending, disjoint rank intervals with rational endpoints. Their indicators are differences of two cut indicators. The corresponding count is bounded by B. Taking $y=0$ and the countable union shows that for almost every x the function $R(\cdot,x)$ has strictly decreasing ranks along a set of real four-term progressions of measure zero in the start and positive step variables. Null sets at the rank boundaries may be dropped by the single-site law and the bounded marginal densities.

## 5. No conditional atoms

Consider a nonincreasing representative for such an x. In any interval J whose length is less than one third of its distance to the ends of $(0,1)$, the support of its variation measure has at most two interior points. Otherwise choose three interior support points $a<b<c$. Choose $p\in(a,b)$ and $q\in(b,c)$ near a and c respectively, so that $2p-q<a$ and $2q-p>c$. Then
$$
                         2p-q,\quad p,\quad q,\quad 2q-p
$$
lie in $(0,1)$ and their three open gaps contain a,b,c respectively. These strict inequalities persist on an open set of pairs p,q. The rank strictly drops in every gap since each contains a point of the support of the variation measure. The original representative agrees at the sites for almost every pair by linearity, and the map to start and step is invertible. This contradicts Section 4.

A countable cover by these J proves that for almost every x and almost every t there is an interval containing t on which the rank is almost everywhere constant with value $R(t,x)$. The assertion is measurable by testing rational subintervals and the integral of $|R(s,x)-R(t,x)|$ there. Hence for almost every t the law of $R(t,x)$ in x has no atoms. Indeed if it had an atom r at such a t, then for a positive measure of x the set of s with $R(s,x)=r$ would have positive length, contradicting the atomless uniform marginal of R.

## 6. Local parity separation

Take a t with the preceding property, also a Lebesgue point for each conditional probability of a rational rank interval and dyadic residue. Pass to a sequence of small concentric intervals about t in scaled coordinates, taking N sufficiently large for each interval. For the labels in each of these intervals use relative spatial coordinates and retain the original absolute normalized ranks $R_N$. By differentiation and the single-site law the joint distribution tends to uniform spatial coordinate independent of the limiting rank and residues with their law at t. To see the independence, require convergence also on a countable dense family of fixed relative subintervals and diagonalize. Choose the lengths L in labels tending to infinity so slowly in relative shrinkage that the number of ascending triples is $o(L^2)$, possible because $A=o(N^2)$ before restricting.

In these intervals the descending triples are also $o(L^2)$. Sample a three-term progression of positive step uniformly in the interval. Any limiting pair law of its first and second ranks consists of independent copies of the rank law at t. Indeed take two independent labels and restrict their relative positions to the region where they form the first pair of an admissible progression. The boundary has zero measure, the region has positive measure, and the ranks are independent of their own positions in the limit. The second and third ranks have the same product law by using the corresponding other region. Since the rank law has no atoms, each of the two comparison signs has probability $1/2+o(1)$ of ascent. The probability of two ascents is $o(1)$, so that of two descents is $o(1)$ as well.

Apply the parity separation argument in [Long triples around a balanced centre, Section 3](../centre.tex) to the central quarter of the interval. Each parity there has size $L/8+O(1)$, greater than the required one twentieth of the ambient length, and both reflections for a pair in the central quarter stay inside the ambient interval. The argument only needs sparsity of the triples tested there, which follows from the estimate for all triples of both signs. Rounding the ambient interval to an integer translate of $[-2m,2m]$ costs at most a bounded number of endpoints. Thus after deleting $o(L)$ labels, one parity wholly precedes the other.

For fixed depth j apply the same argument inside each fixed dyadic class at all lesser depths, using progression coordinates. A class has length proportional to L and still has $o(L^2)$ triples of either sign. Its central quarter agrees with the intersection with the original central quarter up to bounded endpoint errors. Pooling the finitely many deletions makes all $q=2^j$ classes follow a binary order there, with one child preceding the other at each split. The central quarter has the same limiting rank and residue law as the whole small interval. Hence at every rational cut b at most one class can have a limiting conditional early fraction strictly between zero and one at t. Indeed after the deletions the cut can divide at most one class.

Each of the q conditional early fractions is nondecreasing in t up to null sets by Section 4, since conditioning on the residue only restricts x. Thresholding each fraction at $1/2$ gives one terminal interval per class, with total error in the limit at most $1/(2q)$. The single-site law transfers this to the actual cuts since the interval endpoints in t are null. For moving cuts, pass to a subsequence on which the cut fraction converges, and use arbitrarily close rational thresholds. Changing the cut fraction by $\epsilon$ changes at most $\epsilon N+O(1)$ labels. This proves the claimed approximation with uniform error by contradiction, since the extractions can start on any subsequence. Spatial monotonicity of the limiting densities follows directly from Section 4, including for convergent moving thresholds by atomlessness of the marginal rank. This proves the cut lemma.

## 7. First attainment of half the window

The stopping time exists by considering the root window. At that time all windows have at most $\lceil M/2\rceil$ visited labels, since one arrival increases any count by at most one.

Suppose the theorem without the lower step bound fails along $M\to\infty$, allowing the listing to vary. We can then arrange $A+B=o(M^2)$ in the chosen parent and the two children. Use Sections 1–6 in each, extracting common subsequences and convergence of the three cut fractions.

In either child, at the stopping time, the limiting early fraction as a function of its own scaled position is nondecreasing. Its total mean is at most $1/2$. Consequently its first half has mean at most $1/2$. The two first halves are exactly the two parities of the parent up to rounding. Together they have mean $1/2$ at the stopping time, so each has mean $1/2$. For a nondecreasing function the first half can equal the full average only if the function is constant almost everywhere. Hence the early fraction in each child is identically $1/2$ in the limit.

The conditional early fractions in the two parities of the parent are therefore both $1/2$ almost everywhere. Indeed the first halves of the children reproduce the entire parent in their respective parities, and any fixed subinterval in the parent corresponds to the linearly rescaled subinterval there up to rounding. Equality on all rational subintervals gives the almost everywhere assertion. The parent cut tends to rank $1/2$. This contradicts Section 6 at depth one, proving the bound with some absolute $c_0>0$. Finally a step of specified sign and magnitude has at most M possible starts for each length. Excluding magnitudes below $\eta M$ costs at most $2\eta M^2$ for the two counts combined. Take $\eta=c_0/4$ and $c=c_0/2$.

The proof locates many triples of one orientation under avoidance of four. Their possible fourth terms may already have arrived. Neither an avoiding listing nor a contradiction for all listings follows.

[Fixed initial segments and bounded anchors](anchors.md) gives a consequence along scales with few inward triples, and an example showing why the qualification about moving windows matters. [Finite checks](outward_checks.py) · [Output](outward_checks.txt). Run `make outward-tests` from the repository root with Python 3.10+ and assertions enabled. This also checks the finite certificate used in Section 1. The other tests are illustrations and checks of individual steps.

[Alternating sums in occurrence order](sums.md) and [Almost every numerical centre](pivots.md) give an independent reflection argument on a fixed ray. In any listing, almost all numerical centres have arbitrarily many ordered triples of step comparable to the window length, with both endpoints on the ray. The proof uses a compact group limit as in Section 3, with only finitely many phases, and avoids any hypothesis on the rate at which the ray is covered.
