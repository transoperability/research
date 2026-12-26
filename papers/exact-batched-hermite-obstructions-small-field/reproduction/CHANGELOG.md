# Changelog

## 1.0.3 (2026-12-25)
- Post-release review revision of version 1.0.2 (`doi:10.5281/zenodo.25615288`).
- Scoped Theorem 3.1(1), its proof, and the abstract ring-collapse statement with the required hypothesis that some index $\ell \ge 2$ satisfies $\deg Z_{S_\ell} \ge 1$ (so a constant shift of $R_\ell$ is admissible); added the complementary case where every $\ell \ge 2$ has $S_\ell = \emptyset$ (so $\Delta$ is constant in $\gamma$ and the bound holds).
- Separated candidate and released-archive hashes for v1.0.2 in `RUN_RECORD.md` and recorded v1.0.3 build hashes.
- Unified the abstract sharpness condition to $|F| \ge L-1$, ordered Example 1 coefficients as $(133, -26, 1) \equiv (32, 75, 1) \pmod{101}$, added the explicit monic-$C_\ell$ nonzero-coefficient line to Theorem 3.1(1)'s proof, and closed Open Question 2 (maximum pairwise unit-difference subset in $\mathbb{Z}/n\mathbb{Z}$ has exact cardinality $p$, the smallest prime divisor of $n$) while promoting the result into Theorem 3.1(1).
- Added the $L=1$ boundary note to Theorem 2.1(2), cleaned `pdfkeywords` to topical terms only, added `www.transoperability.org` to the author block, and kept `verify.py` byte-identical to v1.0.2.
- Renamed archive root folder to `exact-batched-hermite-obstructions-small-field-reproduction-1.0.3`.

## 1.0.2 (2026-12-24)
- Post-release review revision of version 1.0.1 (`doi:10.5281/zenodo.25547295`).
- Scoped Theorem 2.1(2) and the abstract sharpness claim: attainment of $L-1$ bad challenges requires the sets $S_\ell$ to share a point (or more generally $\deg \operatorname{lcm}\{C_\ell : c_\ell \ne 0\} < \deg Z_S$); added exact necessary and sufficient proof and the $\mathbb{F}_7$ heterogeneous counterexample (Remark 2.2).
- Scoped Theorem 2.1(3) and the abstract small-field collapse claim: collapse at $L \ge q+1$ over $\mathbb{F}_q$ requires $S_2$ and $S_{q+1}$ to share a point ($\deg \operatorname{lcm}(C_2, C_{q+1}) < \deg Z_S$); updated the proof and added the $\mathbb{F}_2$ counterexample (Remark 2.2).
- Scoped Theorem 3.1(1) failure of the $(L-1)$-challenge bound to composite $n$ and $L \ge 2$ (noting prime $n$ and $L=1$ preserve the bound).
- Replaced the arbitrary "$p \mid n$ lift of $\mathbb{F}_p$" example in Theorem 3.1(1) with $\{0, 1, \dots, p-1\}$ where $p$ is the smallest prime divisor of $n$ (noting the $n=15, p=5$ counterexample where $3 - 0$ is not a unit).
- Added explicit definition of $B_{r-1}(X)$ before Theorem 3.1(1), refined abstract wording from "unless" to a sufficient condition, clarified shift direction $\tilde{R}_\ell = R_\ell - e_\ell \cdot 1$ in Example 1, removed the pre-deposit status label from page 1 and documentation, updated the house affiliation block, and added an Open Questions section.
- Updated `verify.py` to check the $\mathbb{Z}/15\mathbb{Z}$ $5\gamma$ counterexample and all post-release review scope counterexamples, compute control counts dynamically, and support `--negative` (exiting 1) while rejecting unknown CLI flags (exiting 2).
- Renamed archive root folder to `exact-batched-hermite-obstructions-small-field-reproduction-1.0.2`.

## 1.0.1 (2026-12-23)
- Post-release review revision of public version 1.0.0 (`doi:10.5281/zenodo.25289028`).
- Corrected Theorem 3.1 part (1) (unit regime) and the echoed sentence in the abstract: over $R = \mathbb{Z}/n\mathbb{Z}$ with unit point differences, only the honest-case batched obstruction identity (Theorem 2.1 part (1)) and the existence and uniqueness of each Hermite interpolant $R_\ell$ and quotient $Q_\ell$ transfer verbatim. Added the explicit $\mathbb{Z}/15\mathbb{Z}$ counterexample ($S = \{(0,1),(1,1)\}$, $L=2$, $\tilde{R}_2 = R_2 - 5$, accepted at $\gamma \in \{0,3,6,9,12\}$) and the Vandermonde argument for unit-difference challenge subsets.
- Kept `verify.py` unchanged byte-for-byte from version 1.0.0. Recompiled `paper/main.pdf` and regenerated `SHA256SUMS`.

## 1.0.0 (2026-12-16)
- Proved the characteristic-free batched Hasse-Hermite quotient obstruction identity for $L \ge 2$ polynomials across heterogeneous multiplicity subsets $S_\ell \preceq S$, establishing the $L - 1$ challenge cancellation bound and small-field collapse over $\mathbb{F}_q$ when $L \ge q + 1$.
- Proved the commutative ring $\mathbb{Z}/n\mathbb{Z}$ unit-difference dichotomy and exact zero-divisor kernel cardinality $g = \gcd(z_2 - z_1, n) > 1$ ($g - 1$ false-positive degree-$<2$ interpolants).
- Implemented pure-integer `verify.py` replaying $5{,}824$ baseline distinct-point cases, $10$ batched Hasse-Hermite cases, exact $\mathbb{F}_{101}$ cancellation ($\gamma \in \{7, 19\}$), $\mathbb{F}_5$ collapse ($5/5$ challenges), $\mathbb{Z}/15\mathbb{Z}$ unit and zero-divisor kernel counts ($3, 5$), and negative controls ($4/4$).
