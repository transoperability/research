# Asymmetric-Cost Anchored k-Modal Local Minimax Bracketing on Finite Integer Grids

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-24 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25601988](https://doi.org/10.5281/zenodo.25601988) · [All versions: 10.5281/zenodo.25314010](https://doi.org/10.5281/zenodo.25314010) · [Zenodo record](https://zenodo.org/records/25601988)

**Keywords:** local minimax bracketing, asymmetric probe cost, anchored bracket, mirror-cost dominance, capacity identity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We switch the unit-cost probe assumption of k-modal local minimax bracketing on finite integer grids (baseline Concept DOI 10.5281/zenodo.24974517) to directional asymmetric probe costs (a, b) ∈ ℤ_(> 0)², where querying strictly left of the current incumbent anchor costs a and querying strictly right costs b. We prove three exact discrete results: (1) an arm-transfer recurrence S_(a, b)(B) characterizing all minimax-resolvable anchored brackets (ℓ, r) within budget B, together with downward closure; (2) for a ≤ b, mirror-cost dominance (1, r) ∈ S_(a, b)(B) ⇒ (r, 1) ∈ S_(a, b)(B), the exact endpoint-capacity identity M_(a, b)(B) = L_(a, b)(B + a) − 1, and a coupled arm-sum envelope together with an exact Fibonacci recovery M_(1, 1)(B) = F_(B + 3) − 1, while proving that for every a < b the box bound is strict at budget B = b (e.g., M_(1, 2)(2) = 3 < 4; strictness also occurs at later budgets such as M_(1, 2)(6) = 14 < 16); and (3) an anchored valley reduction (requiring no modality assumption beyond the sentinel inequalities, with the k-modal baseline as the motivating case) guaranteeing local-minimum resolution within budget B whenever (ℓ, r) ∈ S_(a, b)(B), with an explicit orientation-reversal separation where (N = 5, x = 4) resolves in B = 3 for (a, b) = (1, 2) whereas (N = 5, x = 2) requires B = 5. All claims are verified by a pure-integer Python suite (85 test cases, zero floats, dual-mode invariant).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| asymmetric-cost-anchored-k-modal-local-reproduction-1.0.2.zip | 125,422 | `b79d27a314ac341277484c1c63e43db4a98c00ffcaa1c0719c5008039a6bee75` | [Zenodo](https://zenodo.org/records/25601988/files/asymmetric-cost-anchored-k-modal-local-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_asymmetric-cost-anchored-k-modal-local.pdf](Jung_2026_asymmetric-cost-anchored-k-modal-local.pdf) | 114,406 | `970f686c00746dff9113a4500903508f38fb3445a0185243ed854e00f68abb81` | [Zenodo](https://zenodo.org/records/25601988/files/Jung_2026_asymmetric-cost-anchored-k-modal-local.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `Jung_2026_asymmetric-cost-bracketing_1.0.2.tex`, `README.md`, `SHA256SUMS`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_asymmetric_cost_bracketing_20261215.py` (-ISB, -ISBO): `ASYMMETRIC_COST_BRACKETING_PASS total=85 T1=36 T2=45 T3=2 boundary=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25601988](https://doi.org/10.5281/zenodo.25601988) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548115](https://doi.org/10.5281/zenodo.25548115) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25314011](https://doi.org/10.5281/zenodo.25314011) |

## Cite

```bibtex
@misc{jung25314010,
  author = {Jung, Henry Chan},
  title = {Asymmetric-Cost Anchored k-Modal Local Minimax Bracketing on Finite Integer Grids},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25601988}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
