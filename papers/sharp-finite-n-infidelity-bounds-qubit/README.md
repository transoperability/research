# Sharp Finite-N Infidelity Bounds and Qubit Asymptotics for Port-Based State Exclusion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25852546](https://doi.org/10.5281/zenodo.25852546) · [All versions: 10.5281/zenodo.25852545](https://doi.org/10.5281/zenodo.25852545) · [Zenodo record](https://zenodo.org/records/25852546)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, port-based teleportation, exact state exclusion, entanglement reuse, Bell-projector algebra, bivariate polynomial positivity, exact rational verification

## Abstract

Raj, Studziński, and Strelchuk (arXiv:2612.48981v1) proved that three ports suffice for exact state exclusion in port-based teleportation in every local dimension d ≥ 2, established the leading joint infidelity scaling 1 - F_opt^(N,d) = (1)/(4(d^2 - 2)N) + O_d(N^-2) via two finite-N lower bounds B₁(N, d) and B₂(N, d) (Theorem 4), and classified all symmetric exact qubit POVMs (Theorems 5–6). We sharpen both the finite-N lower bound and the subleading qubit asymptotics across the entire parameter domain N ≥ 3, d ≥ 2. First, factoring the spectator sum R = ∑_j=2^N _j = V V^ through its n × n port-Gram matrix (n = N − 1) yields the exact spectral ceiling M_+ = (n + d)/(d + 1) on ker (Π₁)—strictly improving the triangle bound nb for every (n, d) ≠ (2, 2)—together with the exact alternating four-point correlation 𝔼₀[T_(j)T_(k)T_(j)T_(k)] = (6 − d²)/(d² − 1)⁴ (strictly negative for every d ≥ 3) and closed-form fourth moment 𝔼₀[Z⁴] (). Second, substituting M₊ and 𝔼₀[Z⁴] at t = 1/((2n + 1)b) produces a closed-form rational lower bound L_(exact)(N, d) that is strictly positive and strictly dominates max (B₁(N, d), B₂(N, d)) for all N ≥ 3 and d ≥ 2, eliminating the vacuous regime 2n < 3(d² − 2) of B₂ and tightening the O(n⁻²) remainder constant by 7.80× at d = 2, 24.95× at d = 3, and 297.89× at d = 10 (). Third, for symmetric qubit exact state-exclusion POVMs with quadratic interior tilt b_r(γ) = (4)/(3N)(1 + γ(z_r^2 - 4)/((N-1)(N-2))), exact finite-N spin moments yield 1 - F_joint(γ) = (1)/(8N) + (C_2(γ))/(N^2) + O(N^-3) with C_2(γ) = (29)/(192) + (15)/(8)(γ - (5)/(24))^2 (). The unique root-free optimal tilt γ^(*) = 5/24 lowers C₂ from 159/512 (uniform-like G^(U), γ = 1/2) to 29/192 (a 245/1536, or 51.36%, reduction), and even the flat interior POVM γ = 0 (C₂ = 119/512) strictly outperforms G^(U) by 5/64; all three families satisfy strict universal admissibility 0 < b_(r)^(flat) < b_(r)^(poly) < b_(r)^(U) ≤ u_(r) for every N ≥ 5. A standalone pure-integer Python verifier checks all finite identities, 253 pairs (N, d), and exact integer-square-root-bracketed qubit orderings F_(poly) > F_(flat) > F_(U) for N ∈ {5, …, 12}; all universal infinite-family inequalities are proved algebraically in the text.

Open question. Exact O(N⁻²) infidelity constant for qudits (d ≥ 3). Does the symmetric exact state-exclusion POVM in local dimension d ≥ 3 admit a root-free polynomial interior parameterization minimizing the O(N⁻²) joint infidelity coefficient, and how does its optimal constant compare with the c₂^(new)(d) lower-bound remainder of Theorem (in the paper)(c)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-finite-n-infidelity-bounds-qubit-reproduction-1.0.0.zip | 144,437 | `8688ebb4ca057eeb1411955bfaa8857b7a8c8bbd128bce6bd2dc4f8ef74300be` | [Zenodo](https://zenodo.org/records/25852546/files/sharp-finite-n-infidelity-bounds-qubit-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_sharp-finite-n-infidelity-bounds-qubit.pdf](Jung_2026_sharp-finite-n-infidelity-bounds-qubit.pdf) | 130,557 | `307922e4e7ec7867e8818356aafd4389459d5c1375fa5a8ace05dda1fa30d97a` | [Zenodo](https://zenodo.org/records/25852546/files/Jung_2026_sharp-finite-n-infidelity-bounds-qubit.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_pbt_exclusion_sharp_bounds.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_pbt_exclusion_sharp_bounds.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_PBT_EXCLUSION_SHARP_BOUNDS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25852546](https://doi.org/10.5281/zenodo.25852546) |

## Cite

```bibtex
@misc{jung25852545,
  author = {Jung, Henry Chan},
  title = {Sharp Finite-N Infidelity Bounds and Qubit Asymptotics for Port-Based State Exclusion},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25852546}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
