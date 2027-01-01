# Simultaneous optimality of descending cyclic suffixes for deletion-ball intersections

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25732026](https://doi.org/10.5281/zenodo.25732026) · [All versions: 10.5281/zenodo.24704917](https://doi.org/10.5281/zenodo.24704917) · [Zenodo record](https://zenodo.org/records/25732026)

**Keywords:** sequence reconstruction, deletion channels, Levenshtein distance, common subsequences, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Wang, Li, and Fu conjectured that for q ≥ 4 symbols and large lengths, the maximum t-deletion ball intersection among words at deletion distance at least 2 is attained by attaching an ascending cyclic suffix to the fixed prefixes (01201, 10210). We prove that for these fixed prefixes, every alphabet size q ≥ 4, every common suffix length m ≥ 1, and every deletion count 0 ≤ t ≤ 5 + m simultaneously, the descending cyclic suffix w^(rev) (w_(i)^(rev) ≡ −i (mod q)) maximizes |D_(t)(01201 ∘ w) ∩ D_(t)(10210 ∘ w)| among all common suffixes w ∈ Σ_(q)^(m), while preserving deletion distance d_(L) = 2 (). Appending a shared symbol a replaces only the generating polynomial E_(a)(z) of common subsequences ending in a by z(1 + ∑_(i)E_(i)(z)), which dominates every E_(i)(z) coefficientwise (). Because the 18 initial common subsequences of (01201, 10210) have totally ordered ending-symbol polynomials 0 = E_(q − 1) = ⋯ = E₃ ≼ E₂ ≼ E₁ = E₀ (), a permutation-coupling induction shows that replacing a minimum entry at each step dominates every competing common suffix in every degree, and the same argument applies to any equal-length prefix pair with totally ordered initial polynomials (Remark). As an analytic consequence of the recurrence, for every q ≥ 4 and every n ≥ 6 the gain over the ascending suffix satisfies Δ_(q)(n, 2) = Δ_(q)(n, 3) = 0 and Δ_(q)(n, 4) = 2, while for every n ≥ 7 we have Δ₄(n, 5) = 2n − 13 and Δ_(q)(n, 5) = 2n − 11 for q ≥ 5 (Corollary). Exact enumeration independently confirms the recurrence and optimality over all 5,269 common suffixes of lengths 1 ≤ m ≤ 5 for q ∈ {4, 5}, extends the quaternary gain formulas through n = 79, and preserves the finite double-transposition, quaternary (N₄(6, 2, 4) = 13, N₄(7, 2, 4) = 27), and ternary boundary (N₃(7, 2, 4) = 21) results. Initial ties yield 2(q − 3)! distinct equally optimal periodic sequences, so for every m ≥ q − 1 there are at least 2(q − 3)! distinct simultaneously optimal common suffixes of length m (whereas at q = 4, m = 1, w = 3 is the unique simultaneously optimal length-1 suffix). The theorem fixes both prefixes and requires a shared suffix. For sufficiently large n, a later paper of Wang, Li, and Fu determines N_(q)(n, 2, t) over all pairs; combined with their results, the descending pair attains the global maximum for 2 ≤ t ≤ q + 1 and falls below it for t ≥ q + 2.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| simultaneous-optimality-descending-cyclic-suffixes-deletion-reproduction-1.0.4.zip |  | `eeba2884c13220b43ce15332b08e1730ab3949774ba8d8de9a7e0106247de575` | [Zenodo](https://zenodo.org/records/25732026/files/simultaneous-optimality-descending-cyclic-suffixes-deletion-reproduction-1.0.4.zip?download=1) |
| Jung_2026_simultaneous-optimality-descending-cyclic-suffixes-deletion.pdf |  | `c8ce3423a67eec826346e9c7e846a4cddeb0b0bfbd4a2ae5c8db70738e001fe6` | [Zenodo](https://zenodo.org/records/25732026/files/Jung_2026_simultaneous-optimality-descending-cyclic-suffixes-deletion.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SeqReconRefutation.lean`: `'t3_linear_growth' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_common_suffix_optimality.py` (-ISB, -ISBO): `COMMON_SUFFIX_OPT_PASS q4_exh=1364 q5_exh=3905 total_exh=5269 gen_prefix_exh=340 cor1_q4_7_n6_40=OK q4_m1_unique=OK q4_t`
- `verify_vita_seq_recon_v1.py` (-ISB, -ISBO): `VITA_SEQ_RECON_PASS q3_ctrl=3 q4_exh=5..7 q4_wit=54 q5_wit=6`
- `verify_wlf_boundary.py` (-ISB, -ISBO): `WLF_BOUNDARY_PASS`
- `verify_wlf_orbits.py` (-ISB, -ISBO): `PASS WLF_7_4_ORBITS: 30-word prefilter, max=21, 15 extremal pairs in 3 orbits (3,6,6)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25732026](https://doi.org/10.5281/zenodo.25732026) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25640318](https://doi.org/10.5281/zenodo.25640318) |

## Cite

```bibtex
@misc{jung24704917,
  author = {Jung, Henry Chan},
  title = {Simultaneous optimality of descending cyclic suffixes for deletion-ball intersections},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25732026}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
