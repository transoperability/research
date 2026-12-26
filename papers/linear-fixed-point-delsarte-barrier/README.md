# An Explicit Rate-1/2 Real-Code Barrier to Multi-Degree Delsarte–Farkas Bounds and Componentwise Dual Weight-3 Packing for Linear Boolean Fixed-Point Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25616810](https://doi.org/10.5281/zenodo.25616810) · [All versions: 10.5281/zenodo.25314321](https://doi.org/10.5281/zenodo.25314321) · [Zenodo record](https://zenodo.org/records/25616810)

**Keywords:** Boolean networks, Delsarte linear programming, Krawtchouk polynomials, binary linear codes, oriented graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Does an asymptotic family of multi-degree Delsarte–Farkas polynomials, paired with the Dual Weight-3 Packing Bound A₃(C^(⟂)) ≥ n₊ and the General Codimension-c Support Rank Bound w_(max)(C) ≤ W(n, k), push the asymptotic linear fixed-point rate k_(max)^(lin)(n)/n of oriented graphs with Δ⁺(A) ≤ 2 strictly below 1/2? We resolve this open question in the negative with an explicit infinite family of actual binary linear codes C_a = Simplex(2^a - 1) S_6^ t_a, t_a = ((2^a - 1)(2^a - 8))/(12) ∈ Z_>0 (a ≥ 4), where S₆ is the formally self-dual [6, 3, 3] shortened Hamming code (W_(S₆)(z) = W_(S₆^(⟂))(z) = 1 + 4z³ + 3z⁴). Every C_(a) satisfies full support (n₊ = n_(a)), d_(min)(C_(a)) = 3, 1 ∉ C_(a), exact equality A₃(C_(a)^(⟂)) = n_(a), and the codimension-c maximum-weight ceiling w_(max)(C_(a)) ≤ W(n_(a), k_(a)), while attaining rate k_(a)/n_(a) = 1/2 − Θ(n_(a)^(−1/2)) → 1/2. Consequently, no coding-theoretic bound relying solely on these global invariants—whether linear, semidefinite, or exact binary-linear-code realizability from these invariants alone—can separate the asymptotic rate from 1/2. At finite orders, three exact integer-scaled primal LP witnesses at (17, 8), (18, 9), and (24, 13) show that the multi-degree Delsarte–Farkas LP fails to eliminate k = ⌊n/2⌋ at n = 17 and n = 18, and that the LP relaxation already reaches rate 13/24 > 1/2 at n = 24. Independently, for actual linear fixed-point codes Fix (A) (where w_(max)(C) ≥ k and the w_(max)(C) = n − 1 case is bounded directly), the codimension-c inequality yields the universal systematic-basis ceiling k ≤ max (⌊4n/7⌋, ⌊(3n − 3)/5⌋). Finally, we pinpoint the missing local invariant: a Zero-Support-Crossing Lemma proves that every full-support linear fixed-point code C = Fix (A) satisfies Componentwise Dual Weight-3 Packing A₃((C^((i)))^(⟂)) ≥ |V_(i)| on every direct-sum summand, immediately refuting C_(a) via A₃(S₆^(⟂)) = 4 < 6.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_linear-fixed-point-delsarte-barrier.pdf](Jung_2026_linear-fixed-point-delsarte-barrier.pdf) | 141,162 | `ede53b253cc6b87cc9ab0f387fcc6efb595dc6be63da9204aa7e59735c07ff41` | [Zenodo](https://zenodo.org/records/25616810/files/Jung_2026_linear-fixed-point-delsarte-barrier.pdf?download=1) |
| linear-fixed-point-delsarte-barrier-reproduction-1.0.2.zip | 159,441 | `3a2a4d8ee9d4e2827be24e2888565caac2cc525f14fc96df150b9730239abb02` | [Zenodo](https://zenodo.org/records/25616810/files/linear-fixed-point-delsarte-barrier-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_delsarte_barrier.py` (-ISB, -ISBO): `ALL DELSARTE BARRIER CHECKS PASS (0 FAIL)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25616810](https://doi.org/10.5281/zenodo.25616810) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548693](https://doi.org/10.5281/zenodo.25548693) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25314322](https://doi.org/10.5281/zenodo.25314322) |

## Cite

```bibtex
@misc{jung25314321,
  author = {Jung, Henry Chan},
  title = {An Explicit Rate-1/2 Real-Code Barrier to Multi-Degree Delsarte–Farkas Bounds and Componentwise Dual Weight-3 Packing for Linear Boolean Fixed-Point Codes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25616810}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
