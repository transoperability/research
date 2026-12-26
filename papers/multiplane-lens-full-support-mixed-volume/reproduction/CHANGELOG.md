# Changes

## Version 1.0.4 (December 2026)

- **Physical-image record update (post-release review)**: Added citation to I. Besevic (2026, `doi:10.5281/zenodo.24695259`) for the 29-image construction at $(2,2)$ (accounting for all 33 complex non-pole solutions) and the 145-image construction at $(2,2,2)$ in the Abstract, Remark 1, Table 1, and References, updating the open physical gap at $(2,2)$ to 29–33.
- **Prior-work attribution & BKK references**: Refined the attribution of An (2026, `arXiv:2610.25594`) to credit the multilinearity derivation of Eq. (18), the unit-mass bound $2\cdot 3^{K-1}$, and the strict-improvement argument over Perry's bound (§4.2); added primary BKK references (Bernstein 1975, Kouchnirenko 1976, Khovanskii 1978), unified spelling to "Bernstein", and clarified the generic coordinate translation and pole-avoidance step in the Abstract and Remark 1.
- **Proof & exposition completions**: Added the explicit elementary-symmetric-polynomial proof of $u_K \le \sum_{j=0}^K e_j^2 < E_K^2 + O_K^2$ ($K\ge 2$, $g_j\ge 1$) in Section 1, stated physical scope (no shear/continuous matter and $K=1$ comparison with $5g-5$), fixed the normalized mixed-volume convention in Section 2, added predecessor completeness in Theorem 4, added the Perry base $(1+g)^2$ comparison and error-term bound $|\beta\lambda_-(g)^K| < 1/2$ in Theorem 5, and tightened Table 1 (`{1,2,3}^2` range 6–118 and 18-profile wording).
- **Verifier & packaging**: Added `--help` / unknown-flag handling to `verification/verify_multiplane_mixed_volume.py`, moved inline version-change notes to `CHANGELOG.md`, aligned the checksum manifest to `SHA256SUMS.txt`, and updated `CITATION.cff` with the concept DOI `10.5281/zenodo.25066068`.

## Version 1.0.3

- **Table 1 Perry bound correction (post-release review)**: Corrected five entries in the Perry $E_K^2 + O_K^2$ column of Table 1 to exact values under the definition $E_K^2 + O_K^2 = \frac{1}{2}(\prod_j (1+g_j)^2 + \prod_j (1-g_j)^2)$: $(1,1)=8$, $(2,2)=41$, $(1,1,1)=32$, $(2,2,1)=162$, $(2,2,2)=365$, $(1^5)=512$, $(1^6)=2048$ (and noted the unit-mass formula $2 \cdot 4^{K-1}$ vs. $u_K = 2 \cdot 3^{K-1}$).
- **Verifier update**: Added exact integer verification of all seven Table 1 Perry bounds and the unit-mass law (`T4.1`), plus a `--negative` failure-trap CLI mode exiting with status code `2` (pure stdlib, zero floats, zero asserts).
- **Phrasing & metadata**: Clarified Abstract scope and Theorem 5(1) per-plane growth base phrasing, updated page 1 version/DOI block (`Version 1.0.3 | doi:10.5281/zenodo.25548405 | Previous version: doi:10.5281/zenodo.25301252`), and updated `CITATION.cff`. All theorems, proofs, $u_K$, and $\operatorname{MV}_{2K}$ values are unchanged.

## Version 1.0.2

- **Prior-work attribution**: Added citation to J. An, *"Upper bounds on the number of images produced by point-mass lenses at different distances,"* arXiv:2610.25594v1 [math-ph], 18 October 2026, Section 4, Eqs. (18) and (20). Attributed the two-plane BKK bound 33 and the multiplane recurrence to An, and noted that our transfer matrix $T(g)$ and An's matrix $Q(g)$ are conjugate via $S = \operatorname{diag}(1,2)$, i.e., $T(g) = S Q(g) S^{-1} = Q(g)^T$.
- **Contribution framing**: Narrowed the contribution statement to proving An's proposed and numerically verified recurrence unconditionally for all $K \ge 1$ via a three-state prefix bijection using tridiagonal matchings, and replaying small cases in exact arithmetic.
- **Proof normalization correction (Section 3)**: Corrected the auxiliary-variable identification in the proof of Theorem 4 from $v_j := D_+(j) = D_-(j)$ to $v_j := D_+(j) + D_-(j) = 2 D_+(j)$, giving $v_j = 2 g_j D_0(j-1) + v_{j-1}$ so that it matches Eq. (1) identically.
- **Metadata**: Updated version metadata to 1.0.2 (reserved DOI for this version to be assigned upon Zenodo release) while keeping `verification/verify.py` byte-identical to version 1.0.1.
