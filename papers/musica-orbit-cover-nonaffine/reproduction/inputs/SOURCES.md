# Original Paper & Primary Sources

- **Primary target paper**: Drew Flieder, *A Theory of Scales and Orbit Covers*, `arXiv:2604.02373v2` [math.GM], 17 Sep 2026 (preprint submitted to *Proceedings of the 10th Conference on Mathematics and Computation in Music (MCM 2026)*).
- **Specific claim refuted**: **Corollary 4.1** (§4.2, "Affine Classification of Nerves"):
  - Flieder defines an orbit cover `X^{(A)} = { T_i(A) | i in Z_n }` (primitive when `gcd(n, |A|) = 1`, where `|X^{(A)}| = n`) and its nerve complex `N(Z_n^(alpha))` whose `n` maximal `(k-1)`-simplices are the harmonic regions `Delta_x = x - A` (`Proposition 4.1`).
  - `Proposition 4.3` proves the *if* direction: affine automorphisms `f(x) = u*x + v` (`u in Z_n^x`) induce nerve isomorphisms `N(Z_n^(alpha)) ~ N(Z_n^(u * alpha))`.
  - **Corollary 4.1** falsely upgrades this to *"if and only if"* (`N(Z_n^(alpha)) ~ N(Z_n^(beta)) iff beta = u * alpha` for some `u in Z_n^x`).
- **Scope preserved**:
  - `Theorem 3.1`, `Proposition 4.1`, `Proposition 4.2`, `Proposition 4.3` ("if" direction), and `Theorem 4.1` (`n = 7, k = 3`, 5 rotation classes forming 2 affine/nerve orbits) are sound and re-confirmed as positive controls.
- **Related context (classical pitch-class / tiling duality)**:
  - Homometric / Z-related sets in `Z_n` can have identical interval-class multisets while failing affine equivalence (`n = 8, k = 4`), whereas primitive covers (`gcd(n, k) = 1`) forbid trivial stabilizers yet still admit non-affine piecewise-coset nerve isomorphisms starting at `n = 16`.
