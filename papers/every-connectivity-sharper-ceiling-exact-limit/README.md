# Connectivity Families, a Sharper Ceiling, and the Exact Limit 659/28 for a Counterexample to Tuza's Saturation Conjecture

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-31 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25819495](https://doi.org/10.5281/zenodo.25819495) · [All versions: 10.5281/zenodo.25627955](https://doi.org/10.5281/zenodo.25627955) · [Zenodo record](https://zenodo.org/records/25819495)

**Keywords:** Tuza saturation conjecture, saturation number, vertex connectivity, extremal graph theory, fractional charging, clique decomposition, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Lu, Pan, and Zhang (arXiv:2612.41430v1, 24 December 2026) recently disproved Tuza’s 1986 saturation limit conjecture by constructing a 3-connected graph H₁₁₁ on 111 vertices satisfying liminf_(n → ∞)sat (n, H₁₁₁)/n = 47/2 and limsup_(n → ∞)sat (n, H₁₁₁)/n ≥ 47/2 + 1/58. Building directly on their 5-clique architecture and lemmas, we obtain four results with explicit separation between unconditional theorems and conditional extensions. First, we determine the saturation limit of H₁₁₁ on a second residue class: besides n ≡ 10 (mod 28), where Lu, Pan, and Zhang give sat (n, H₁₁₁) = (47n − 380)/2 for large n (limit 47/2), we prove unconditionally _n → ∞ n 11 28 sat(n, H_111)n = (47)/(2) + (1)/(28) = (659)/(28), obtained by matching a repaired Distance-2 argument in Type (II) (3/64) and tight-clique fractional charging with hub-forcing in Type (I) (1/28) against a universal anchor-clique upper bound. Second, for every k ≥ 3, r ≥ 8k + 4, and residue 1 ≤ t < r, we prove the sharper anchor-clique ceiling limsup_(n ≡ s + t (mod r))sat (n, H_(k, r))/n ≤ B₀ + t(k − 2)/r, where s = 4k − 2 and B₀ = (r + 2s − 1)/2; on H₁₁₁ this bounds the global oscillation amplitude inside [1/28, 27/28] (< 1). Third, within the generalized 5-clique template (A, B, C, D, S), we prove that 111 is the unique minimum order under the sufficient conditions used in the Lu–Pan–Zhang proof. Fourth, we construct explicit families H_(k, r) (k ≥ 3, order 4r − 1, κ = k) and pendant-clique families H_(k₀, r)^((q)) (q ∈ {1, 2}, k₀ ∈ {3, 4}, order 5r − 1 for both q, κ = q) satisfying the template hypotheses; for k ≥ 4, the minimum-weight edge is unique; these families are not proved here to be counterexamples, and the oscillation for κ ∈ {1, 2} and k ≥ 4 remains conditional. For t = 2 on H₁₁₁ (n ≡ 12 (mod 28)), the anchor-clique construction attains the upper bound 165/7 = 47/2 + 1/14 and a sharpened Case B (d ≤ 36) argument yields excess 49/674 > 1/14, while the matching multi-clique Case A (L = 4) lower bound is outlined rather than proved in full (so the exact t = 2 limit is not proved here; Song subsequently claimed the full profile 47/2 + i/28, i = 0, …, 4, whose i = 2 value 165/7 matches the ceiling above). For k ≥ 4, the lower bound 1/r and exact t = 1 limits (such as 284/9 for H_(4, 36)) are stated conditionally on the general analogues of Lu–Pan–Zhang Lemmas 3.1–3.4 and the Case A(L) multi-clique charging.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| every-connectivity-sharper-ceiling-exact-limit-reproduction-1.0.5.zip |  | `09bf12c94d596bd1e3d7af1ba9025d601cf4b91f959779ee1a9dee9d1acd11ab` | [Zenodo](https://zenodo.org/records/25819495/files/every-connectivity-sharper-ceiling-exact-limit-reproduction-1.0.5.zip?download=1) |
| Jung_2026_every-connectivity-sharper-ceiling-exact-limit.pdf |  | `c01962d698fe0d5b063c6778c66cfd847566956ab6dc8936e1b32b998af1656e` | [Zenodo](https://zenodo.org/records/25819495/files/Jung_2026_every-connectivity-sharper-ceiling-exact-limit.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `TuzaSaturationSpectrum.lean`, `independent_check_tuza_template.py`, `main.tex`, `verify_anchor_clique_families.py`, `verify_codegree_gap_t1.py`, `verify_lu_pan_zhang_2612_41430.py`, `verify_lu_pan_zhang_2612_41430_c99.c`, `verify_residue_saturated_families.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TuzaSaturationSpectrum.lean`: `'TuzaSaturationSpectrum.T25_zero_gap_exact_limits_summary' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_lu_pan_zhang_2612_41430_c99.c` (-O0, -O3): `STATUS=PASS_ALL PASSED=70/70 NEG=0 MUT=0 FNV1A_64=e83b8251f32120af`
- `independent_check_tuza_template.py` (-ISB, -ISBO): `DONE`
- `verify_anchor_clique_families.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_6ZERO`
- `verify_codegree_gap_t1.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_6ZERO`
- `verify_lu_pan_zhang_2612_41430.py` (-ISB, -ISBO): `STATUS=PASS_ALL PASSED=70/70 NEG=0 MUT=0 FNV1A_64=e83b8251f32120af`
- `verify_residue_saturated_families.py` (-ISB, -ISBO): `SUMMARY | 14/14 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25819495](https://doi.org/10.5281/zenodo.25819495) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25734695](https://doi.org/10.5281/zenodo.25734695) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25729007](https://doi.org/10.5281/zenodo.25729007) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25675856](https://doi.org/10.5281/zenodo.25675856) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25665689](https://doi.org/10.5281/zenodo.25665689) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25627956](https://doi.org/10.5281/zenodo.25627956) |

## Cite

```bibtex
@misc{jung25627955,
  author = {Jung, Henry Chan},
  title = {Connectivity Families, a Sharper Ceiling, and the Exact Limit 659/28 for a Counterexample to Tuza's Saturation Conjecture},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25819495}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
