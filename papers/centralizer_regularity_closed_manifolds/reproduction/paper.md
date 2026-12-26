# Centralizer regularity on closed manifolds

## Abstract

For a \(C^1\) diffeomorphism of a positive-dimensional closed connected smooth manifold, we give an exact characterization of strict centralizer regularity gain in terms of finite directed graphs at arbitrarily fine scales. The associated graph limit recovers the critical centralizer regularity and the maximal displacement supremum of its \(C^s\) centralizers for each noninteger \(s>1\). On each such manifold the pairs consisting of the map's critical regularity and its centralizer's critical regularity are precisely \(1\le r\le s\le\infty\). In dimension at least two we also prescribe the regularity of every nonzero iterate using divisibility by an arbitrary integer \(D\ge2\).

## 1. Problem and conventions

Sang-hyun Kim asks, in Question 5.4 of the problem list of Nariman and Yazdi [1], which \(C^1\) diffeomorphisms of a closed connected smooth manifold have a smoother centralizer and what critical centralizer regularities occur in that case. Write
\[
r(f)=\sup\{t\ge1:f\in\operatorname{Diff}^{t}(M)\},\qquad
c(f)=\sup\{t\ge1:Z^t(f)\setminus\{\mathrm{id}\}\ne\varnothing\},
\]
where \(Z^t(f)=\{g\in\operatorname{Diff}^t(M):gf=fg\}\). We use classical Hölder \(C^{k,\alpha}\) for \(t=k+\alpha\), \(0<\alpha<1\), and ordinary \(C^k\) at integer orders. Both suprema are at least \(1\). For \(f\ne\mathrm{id}\) this follows from \(f\in Z^1(f)\), and for the identity there are nonidentity smooth diffeomorphisms supported in a coordinate ball. For a nonidentity \(f\) one has \(c(f)\ge r(f)\), and for the identity both are infinite. Question 5.4 of [1]

## 2. A graph-limit characterization of strict gain

Embed \(M\) smoothly in \(\mathbb R^N\) and write \(d(x,y)\) for the Euclidean chordal distance. Take nested finite \(\delta_n\)-nets \(X_n\) with \(\delta_n\to0\), and let \(\pi_n\) be a nearest-point choice into \(X_n\). The finite input at scale \(n\) is the graph of \(T_n=\pi_n\circ f|_{X_n}\), with the positions of its vertices. Choose finitely many coordinate balls with compact closures inside larger charts, covering \(M\).

Fix a noninteger \(s>1\) and set \(m=\lfloor s\rfloor+1\). Enumerate all stencils \((p_0,\ldots,p_m;h)\) in those coordinate balls, where \(p_j=\theta(z+jh)\), \(z,h\) are rational coordinate vectors, \(0<|h|\le1\), and \(\theta\) is the coordinate parametrization from the Euclidean ball to \(M\). There is no need to coordinate the enumeration with \(\delta_n\). For a positive integer \(B\) let \(A_{s,B,n}\) be the largest displacement \(\max_{x\in X_n}d(Lx,x)\) of a vertex labeling \(L:X_n\to X_n\) satisfying the following inequalities:
\[
\begin{split}
 B^{-1}d(x,y)-2\delta_n&\le d(Lx,Ly)\le B\,d(x,y)+2\delta_n \quad (x,y\in X_n),\\
 d(LT_nx,T_nLx)&\le (2B+2)\delta_n\quad (x\in X_n),\\
 \left|\sum_{j=0}^{m}(-1)^{m-j}\binom mj\, L(\pi_n p_j)\right|
 &\le B|h|^s+2^m(B+1)\delta_n\quad\text{(first \(n\) stencils)} .
\end{split}
\]
In the third test a vertex is identified with its position in \(\mathbb R^N\). Set \(A_{s,B,n}=0\) if there is no admissible labeling.

**Theorem 1.** For every noninteger \(s>1\),
\[
 \sup_{B\ge1}\limsup_{n\to\infty} A_{s,B,n}
 =
 \sup_{g\in Z^s(f)} \max_{x\in M}d(gx,x).
 \tag{1}
\]
In particular, write \(A_s(f)\) for the left side and let \(Q_t(f)\) be the supremum, over the analogous rational stencils of order \(\lfloor t\rfloor+1\), of \(\left|\Delta_h^{\lfloor t\rfloor+1}(f\circ\theta)(z)\right|/|h|^t\) for each noninteger \(t>1\). Both quantities are determined by the graphs and the chosen geometry. Then
\[
 c(f)>r(f)
 \quad\Longleftrightarrow\quad
 \exists\ \text{noninteger rationals }1<t<s:
 \quad Q_t(f)=\infty,\quad A_s(f)>0 .
 \tag{2}
\]

**Proof.** A \(C^1\) diffeomorphism of a compact smoothly embedded manifold is bi-Lipschitz in chordal distance. Near the diagonal this follows in smooth charts, and away from it by compactness and injectivity. If \(g\in Z^s(f)\), choose \(B\) at least as large as the Lipschitz bounds for \(g,g^{-1},f\) and the order-\(m\) finite-difference bounds for \(g\) in the chosen charts. The labeling \(L=\pi_n\circ g|_{X_n}\) satisfies the first inequality by the two rounding errors. For the second one, compare both \(LT_nx\) and \(T_nLx\) with \(gf(x)=fg(x)\), incurring respectively at most \((1+\operatorname{Lip}g)\delta_n\) and \((1+\operatorname{Lip}f)\delta_n\). For the third inequality each represented output differs from \(g(p_j)\) by at most \((1+\operatorname{Lip}g)\delta_n\), and the sum of the absolute stencil coefficients is \(2^m\). The limit inferior of the maximized displacement is at least \(\max_M d(gx,x)\), by the net property and continuity. This proves one inequality in (1).

Fix \(B\) for the other inequality. A positive limit superior has a subsequence on which maximizing admissible labelings exist and their maximum displacements converge. By compactness take a further diagonal subsequence with convergence of each label on the countable dense union of the nested nets. The first inequality gives a \(B\)-bi-Lipschitz assignment there. Its extension to \(M\) is well defined, continuous, injective, and valued in the closed set \(M\). Call it \(g\). If \(x_n\in X_n\) tends to \(x\), the labels \(L_n(x_n)\) tend to \(g(x)\) on this subsequence: compare with \(L_n(y)\) for a fixed \(y\) in the dense union, take the limit superior using the upper Lipschitz bound, and let \(y\to x\). Applying this to a convergent subsequence of vertices attaining the finite maxima and, conversely, to vertices approximating each \(x\), shows that \(\max_M d(gx,x)\) equals the selected limit superior. Since \(T_n\) differs from \(f|_{X_n}\) by at most \(\delta_n\), taking the limit of the second inequality gives \(gf=fg\).

Every fixed rational stencil is eventually tested. The variable-vertex argument gives its exact finite-difference bound for \(g\) in the limit. Continuity gives the same bound on real stencils in the chart interiors. The local finite-difference characterization of noninteger Hölder–Zygmund classes yields \(g\in C^s\) in each chart. This characterization applies componentwise to the embedded range, and then to the manifold range in local smooth coordinates. The chordal lower bound gives an injective derivative by taking pairs of points on smooth curves through each \(x\). The derivative is invertible because source and target have the same dimension. The inverse function theorem makes the image open, compactness makes it closed, and connectedness gives surjectivity. Thus \(g\in Z^s(f)\), with \(C^s\) inverse. If the limit superior is zero the identity suffices. This proves (1). [Finite differences on bounded Lipschitz domains, §2.4, equation (2.41)](https://users.fmi.uni-jena.de/~novak/nt3.pdf#page=12)

For every stencil point \(p\) the graph values \(T_n(\pi_n p)\) converge to \(f(p)\), so \(Q_t(f)\) is determined by the graph sequence. The same finite-difference theorem gives \(Q_t(f)<\infty\) exactly when \(f\in C^t\). Equation (1) gives \(A_s(f)>0\) exactly when there is a nonidentity \(C^s\) commutor. If \(r(f)<c(f)\), select noninteger rationals \(r(f)<t<s<c(f)\). Conversely the tests in (2) imply \(r(f)\le t<s\le c(f)\). Density of noninteger rationals also gives both critical indices as suprema of the respective passing orders, with 1 adjoined. For each fixed smooth embedding, the forward and reverse arguments for (1) apply to every allowed net sequence, rounding choice, and exhaustive stencil enumeration; its right side is then fixed. Changing the embedding can change chordal distances and the numerical bounds. The tests \(Q_t(f)<\infty\) and \(A_s(f)>0\) still recover the same intrinsic regularity classes and indices by the two equivalences above.

Thus (2) is a necessary and sufficient condition on graph observations. Its tests involve arbitrarily fine scales and an unbounded choice of \(B\). A general geometric classification by dynamical type and a finite-time decision procedure are separate questions.

## 3. Universal realization

**Theorem 2.** Let \(M\) be a closed connected smooth manifold of positive dimension. Among nonidentity \(C^1\) diffeomorphisms the possible pairs
\[
  \bigl(\operatorname{CritReg}(f),\operatorname{CritCent}(f)\bigr)
\]
are exactly \(1\le r\le s\le\infty\). For \(\dim M\ge2\), \(r<s\), and any integer \(D\ge2\), one can choose \(f\) isotopic to the identity and of infinite order with
\[
\operatorname{CritReg}(f^n)=
 \begin{cases}r&D\nmid n,\\ s&D\mid n,\end{cases}
 \qquad n\in\mathbb Z\setminus\{0\}.
\]
The value \(r\) is attained. In this construction with \(\dim M\ge2\) and \(r<s<\infty\), there are separate choices with a nonidentity \(f^D\in C^s\) and with \(Z_{\operatorname{Diff}^s}(f)=\{1\}\). This settles the possible-values part of Question 5.4 in [1], with the additional iterate-selectivity result in dimension at least two.

Necessity follows from \(f\) belonging to its own centralizer. In dimension one a positive-dimensional closed connected manifold is a circle. The circle realization is proved in §3.4. Sections 3.1–3.3 concern dimension at least two.

### 3.1 A dense determining set from a scalar source

Take a Morse function with a unique local maximum \(a\) on \(M\). The usual \(0,1\) handle cancellations along a spanning tree in the handle decomposition of its negative give a unique maximum. This works without orientability: connectivity accounts for the tree of \(0\)-handles, and the cancelling \(1\)-handles each join two different \(0\)-handles. One may also take a unique minimum. See [Ozsváth–Stipsicz–Szabó, Theorem 1.1.8](https://web.math.princeton.edu/~szabo/HeegaardBook.pdf#page=7).

Choose a Riemannian metric Euclidean in Morse coordinates near critical points, and let \(F\) be the time-one negative gradient map. It is a positive scalar expansion \(x\mapsto\lambda x\) near \(a\), and is a positive scalar contraction near a minimum \(p\). For negative time every accumulation point of an orbit is critical. Otherwise the strictly monotone height would have a drop bounded away from zero on arbitrarily late intervals near a noncritical accumulation point. The backward limit set is connected, as a nested intersection of compact closures of connected flow tails, and the critical set is finite. Thus each backward orbit converges to one critical point. The unstable manifolds of all critical points other than \(a\) have dimension less than \(\dim M\), so their union has measure zero. The basin \(W^u_F(a)=\{x:F^{-n}x\to a\}\) is dense.

Within the scalar sink chart let \(U\) be a closed centered ball of radius \(R_0\), and let \(F(x)=\lambda_p x\) there with \(0<\lambda_p<1\). Modify the radial vector field only at radii less than \(\lambda_p R_0/4\), preserving strict radial contraction off 0 and using \(-e^{-1/\rho^2}x\) near 0. Compose its time-one map with a radial cut-off rotation of angle \(2\pi/D\) at the center, supported at radii less than \(\lambda_p R_0/4\). The modified map \(G\) equals \(F\) on a neighborhood of \(\partial U\): a unit-time segment from near \(\partial U\) stays radially above the modified interval, and its endpoint lies outside the rotation support. The two maps send \(U\) onto the same strictly interior ball. The construction therefore glues to a smooth diffeomorphism, with the cuts connected to the original ones by interpolation of the radial fields and rotation angles. At \(p\), as germs, \(G=R\Phi\) with a rotation \(R\) of order \(D\) and a commuting radial time-one map \(\Phi\) infinitely tangent to the identity.

Every noncentral point of \(U\) eventually leaves \(U\) under inverse iteration of \(G\). This follows because the radius decreases strictly forward, and a positive fixed limiting radius would contradict that decrease. For points outside \(U\), all inverse iterates agree with those of \(F\). Hence \(W^u_G(a)\) is dense outside \(U\). The finite inverse exit from \(U\) is into the open exterior, and \(G\) is a homeomorphism, so this basin is dense inside \(U\) too. In particular no generic-centralizer theorem is used by the construction below.

### 3.2 Exact local selectivity at the sink

At a chart origin define a displacement \(x\mapsto x+\epsilon\,\chi(\rho)H_t(\rho)e_1\), where \(\rho=\|x\|\), \(\chi\) is a cut-off equal to 1 near 0, and \(e_1\) belongs to the plane of \(R\). For an attained finite endpoint \(t\ge1\) put
\[
 H_t(\rho)=
 \begin{cases}\rho^t&t\notin\mathbb Z,\\
 \rho^t/\log(1/\rho)&t\in\mathbb Z.
 \end{cases}
\]
For an unattained endpoint \(t>1\) use \(H_t(\rho)=\rho^t\log(1/\rho)\). A sufficiently small \(\epsilon\ne0\) gives a global chart diffeomorphism equal to the identity near the boundary. These are \(C^1\), and the displacement has exact local critical regularity \(t\) with the stated attainment. Indeed \(D^j\) of a radial power away from 0 is \(O(\rho^{t-j})\), with the indicated logarithmic multiplier for the logarithmic choices, and one extra derivative supplies the Hölder bound away from 0. For the Hölder estimate comparing nearby points, split into \(\|x-y\|\ge \min(\|x\|,\|y\|)/2\), using the individual bounds, and the complementary case, using the derivative estimate on the segment. At integer \(t\) the logarithmic denominator gives a continuous derivative of order \(t\) with value zero at 0. For sharpness, restriction to the positive \(e_1\)-axis gives a nonzero constant times \(H_t\). Taylor bounds of higher order would imply an additional positive power of \(\rho\), which these functions lack. In the open case the extra logarithm already contradicts the Taylor–Hölder bound at \(t\). The same endpoint holds for the inverse by the inverse function theorem. On the punctured chart all derivatives of the map and its inverse have polynomial growth in \(1/\rho\), by repeated differentiation of the inverse identity and comparability of radial distances.

Use \(\psi\) of attained regularity \(r\) at \(p\) and set \(A=\psi G\psi^{-1}\). In a punctured neighborhood and for each fixed positive or negative time, each derivative of \(\Phi^n-\mathrm{id}\) is flat. Write the displacement of \(\psi\Phi^n\psi^{-1}\) at \(y=\psi(x)\) as
\[
 \int_0^1 D\psi(x+t(\Phi^n(x)-x))\,(\Phi^n(x)-x)\,dt .
\]
All points of this segment have radius comparable to \(\|x\|\). Differentiation leaves a flat factor in every term, with only polynomial losses from \(\psi,\psi^{-1}\). Every derivative extends by zero at \(p\), by the difference-quotient criterion for extending derivatives of a flat function. Thus \(\psi\Phi^n\psi^{-1}\) is smooth, including for negative \(n\). For \(D\nmid n\),
\[
(\psi R^n\psi^{-1})(y)-R^n y
 =\epsilon H_r(\|\psi^{-1}y\|)(I-R^n)e_1 .
\]
Taking the component along the nonzero fixed vector on the right reconstructs \(\psi^{-1}(y)=y-\epsilon H_r(\|\psi^{-1}y\|)e_1\) from the rotated conjugate. This proves exact regularity \(r\) at \(p\), attained, because any improvement would improve \(\psi^{-1}\). For \(D\mid n\), the rotated factor is the identity and \(A^n\) is smooth. These factorizations concern germs at \(p\); the cut-off rotation and contraction need no global commutation. Away from the fixed point \(p\), \(A\) and all its iterates are smooth, and near \(a\), \(A\) still equals \(F\). Its scalar-source basin is dense by conjugacy. For a finite diagonal pair \(r=s\) use \(A=F\) without the sink construction.

### 3.3 Nonperiodic defect markers enforce the upper endpoint

For finite \(s\) choose \(d=\dim M\) points \(q_i\) on linearly independent rays in the scalar-source chart. Their backward orbits stay in that chart. They lie in distinct aperiodic \(A\)-orbits, because sufficiently far backward two points on the same orbit lie on the same positive scaling ray. Let \(Q_i=\{A^{3j}q_i:0\le j<i\}\) for \(1\le i\le d\), and \(Q=\bigcup_iQ_i\). Use the cut-off maps from §3.2 in disjoint small neighborhoods of \(Q\), at attained or unattained regularity \(s\), to make a global \(B\) fixing \(Q\). Its support and the neighborhoods avoid both fixed points \(a,p\); they can also be chosen to avoid the finitely many points of \(A^{-1}Q\). Then \(f=BAB^{-1}\) is still the same positive scalar expansion in a sufficiently small chart at \(a\). Its source basin stays dense and \(f\) has infinite order because those \(q_i\) are aperiodic.

Let \(S_v(f)\) denote the points at which the germ of \(f\) is not locally \(C^v\), with \(v>s\), or \(v=s\) in the unattained construction. Its aperiodic part is exactly \(B(Q\sqcup A^{-1}Q)\). A point in either set corresponds to exactly one singular factor in the germ \(B A B^{-1}\), and the other factors are smooth and invertible. Distinct marked \(A\)-orbits do not intersect: their backward tails lie on distinct positive scaling rays. On each marked orbit, \(Q_i\) has times \(3j\) and \(A^{-1}Q_i\) has times \(3j-1\). These sets are disjoint, and the support neighborhoods can be chosen to avoid the latter points. At every other aperiodic point all factors are smooth. The possible extra fixed defect \(p\) is excluded from this aperiodic defect set. Thus it intersects its occupied \(f\)-orbits in finite sets of distinct sizes \(2,4,\ldots,2d\).

Any \(h\in Z_{\operatorname{Diff}^v}(f)\) preserves that set, since \(h f h^{-1}=f\), and \(C^v\) changes of coordinates preserve failure of local \(C^v\) regularity. It also preserves periods and therefore each of the distinguishable aperiodic slices. On each occupied orbit it acts by one fixed integer shift, and an invariant finite nonempty subset forces the shift to be zero. In particular it fixes the \(d\) points \(B(q_i)\) and their entire backward orbits. These converge to \(a\), so \(h(a)=a\). On a small common chart the equality \(h(x)=\lambda^n h(\lambda^{-n}x)\) gives \(h(x)=Dh(a)x\) by differentiability. Taking sufficiently far backward orbit points of the \(B(q_i)\) gives \(d\) linearly independent fixed vectors. Indeed these backward iterates equal \(B(A^{-n}q_i)\), and \(B\) is the identity near \(a\). Hence \(Dh(a)=I\), so \(h\) is identity in the chart and on its forward saturation, which is dense. This proves the upper bound and excludes every nonidentity \(C^s\) commutor in the open construction.

For every \(n\ne0\), \(Q\triangle A^{-n}Q\ne\emptyset\) because a nonempty finite set on an aperiodic orbit cannot be translation invariant. At a point of this symmetric difference precisely one of the two coordinate changes is singular in the germ of \(f^n\), and the middle factor is smooth there. It forces the exact ceiling \(s\) for \(f^n\) away from the fixed point \(p\), with attainment matching \(B\). At \(p\) the original exact \(r\) obstruction remains for \(D\nmid n\), since \(B\) is smooth near \(p\), and the germ is smooth for \(D\mid n\). Away from these finite sets, all factors are smooth, so this yields the claimed global iterate regularities and verifies the lower bound on \(\operatorname{CritCent}\) via \(f^D\). In the diagonal case use \(A=F\), so the value is \(r=s\) by this same marker argument and \(f\) itself. The infinite diagonal is realized by the smooth \(F\), and \(r<s=\infty\) by \(A\) alone since \(A^D\) is smooth and nonidentity. The constructions are isotopic to the identity because the basic map is a flow, the radial modifications are supported along an isotopy, and conjugacy preserves the identity component.

### 3.4 All remaining pairs on the circle

Write \(R_\theta\) for the irrational rotation by \(\theta\) on \(\mathbb R/\mathbb Z\). Use the one-dimensional displacement in §3.2 to obtain an orientation-preserving \(H\) of exact attained regularity \(r<\infty\) that is smooth off a finite set \(Q\). Take \(Q=\{0\}\) for \(r=s\), and take \(Q=\{0,1/2\}\) with identical translated displacements for \(r<s\). In the latter case \(H\) commutes with the smooth half-turn \(R_{1/2}\). In both cases \(A=H R_\theta H^{-1}\) is minimal and every defect set at order \(u>r\) is exactly \(S=H(Q\sqcup R_{-\theta}Q)\): at each listed point one coordinate change is singular and the other smooth. This gives \(\operatorname{CritReg}(A)=r\).

For \(r=s\), each \(C^u\) commutor with \(u>r\) preserves \(S\). In the \(H\)-coordinate every continuous commutor of \(R_\theta\) is a rotation, since it agrees with a rotation on one dense orbit. No nonidentity rotation preserves \(\{0,-\theta\}\): a swap would imply \(2\theta=0\bmod1\). Thus \(A\) realizes \((r,r)\). For \(r=s=\infty\) use \(R_\theta\). For \(r<s=\infty\), \(R_{1/2}\) commutes with \(A\) and gives the desired smooth nonidentity commutor.

For \(r<s<\infty\), choose \(q\) outside \(S\cup A(S)\), and use a small chart map \(B\) with sole defect at \(q\), of exact index \(s\) and with the desired attainment. It fixes \(q\) and can be supported away from \(A^{-1}q,Aq\) and \(S\). Put \(f=BAB^{-1}\). At \(r<u<s\), the defect set is \(B(S)\). At \(v>s\), and also at \(v=s\) if the endpoint is open, it is \(B(S)\sqcup\{q,A^{-1}q\}\) by the single-defect argument. A \(C^v\) commutor preserves the two sets and their difference. A swap of \(q\) and \(f^{-1}q=A^{-1}q\) would give \(f^{-2}q=q\); this is impossible by minimality. Fixing \(q\) forces the commutor to be the identity on a dense orbit. Conversely \(B R_{1/2}B^{-1}\) is a nonidentity commutor of class \(C^s\) at a closed endpoint, and of all orders below \(s\) at an open endpoint. Conjugacy by \(B\) preserves membership at \(r\), and the defects for all \(u\in(r,s)\) force exact regularity \(r\). This proves every required pair in dimension one.



## References

1. S. Nariman and M. Yazdi, *Problem list on foliations and diffeomorphism groups*, [arXiv:2503.18274v2](https://arxiv.org/abs/2503.18274v2), 2025, §5.3 "The critical regularity of the centralizer" (contributed by Sang-hyun Kim), Question 5.4.
