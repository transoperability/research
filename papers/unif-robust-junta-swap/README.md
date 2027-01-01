# A Distribution-Swap Corollary for Non-Adaptive Distribution-Robust k-Junta Testing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25657079](https://doi.org/10.5281/zenodo.25657079) · [All versions: 10.5281/zenodo.25615689](https://doi.org/10.5281/zenodo.25615689) · [Zenodo record](https://zenodo.org/records/25657079)

**Keywords:** property testing, k-junta testing, distribution-robust testing, non-adaptive lower bound, total variation distance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Chen, Ferreira Pinto Jr., Harms, and Servedio (Testable Testing: Distribution-Robust Property Testing, arXiv:2611.27033v1) ask whether there exists a non-adaptive distribution-robust k-junta tester with poly(k) complexity (Problem 1.17) and ask for a separation between adaptive and non-adaptive distribution-robust testing (Problem 1.13). In this short note we observe that a direct distribution-swap step applied to the non-adaptive lower bound of Chen, Liu, Servedio, Sheng, and Xie (arXiv:1802.04859, Theorem 1.2 and Lemma 5.1) answers Problem 1.17 in the negative: any non-adaptive {Unif({0, 1}^(n))}-robust k-junta tester with ε = 1/3 and δ = 1/4 requires Ω(2^(k/3)) samples plus queries (for k ≤ n/200, k sufficiently large), which is tight up to the constant in the exponent against the O(2^(k)/ε) non-adaptive distribution-free upper bound obtained from Halevy–Kushilevitz and the Alon–Weinstein self-corrector. Combined with Bshouty’s adaptive Õ(k/ε) k-junta tester, this yields an exponential adaptive versus non-adaptive separation as a corollary, strengthening the polynomial gap already implied by arXiv:2611.27033v1. For the swap step, replacing the YES distribution D = Unif(S) (|S| = m = ⌈36 ⋅ 2^(k)ln n⌉) by Unif({0, 1}^(n)) changes a non-adaptive tester’s s-sample view by at most C(s, 2)/m in total variation distance. An appendix records the arithmetic lemmas for an alternative construction (targeting roughly 1.075^(k), with the finite inequalities certified at 2^(⌊k/12⌋ − 3) for k ≥ 48, n ≥ 8k²); the construction itself is not proved there and is superseded by the main corollary. Exact finite arithmetic checks in Python, C99, and Lean 4 accompany the note.

Open question. Closing the exponent gap: Theorem (in the paper) establishes Ω(2^(k/3)) at ε = 1/3 for k ≤ n/200, while the non-adaptive upper bound is O(2^(k)/ε) [cited in the paper]. Determining the exact constant in the exponent, and the dependence on ε as ε → 0, for non-adaptive uniform-robust k-junta testing remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_unif-robust-junta-swap.pdf |  | `19c6329d5f17001172f37a71ee5c76455f3b10d89e51480c217175da94fa7b91` | [Zenodo](https://zenodo.org/records/25657079/files/Jung_2026_unif-robust-junta-swap.pdf?download=1) |
| unif-robust-junta-swap-reproduction-1.0.2.zip |  | `ad7558412385efa8f50c0807a85396c8336d7a52e90d1f4bc053a092e70986f3` | [Zenodo](https://zenodo.org/records/25657079/files/unif-robust-junta-swap-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, `RobustJuntaLB.axioms.out`, `RobustJuntaLB.lean`, `SHA256SUMS`, `check_independent_robust_junta.out`, `check_independent_robust_junta.py`, `paper`, `verify_robust_junta.c`, `verify_robust_junta.out`, `verify_robust_junta.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `RobustJuntaLB.lean`: `'RobustJuntaLB.thm16_main_tv_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_robust_junta.c` (-O0, -O3): `STATUS: PASS_ALL`
- `check_independent_robust_junta.py` (-ISB, -ISBO): `STATUS: ALL_OK`
- `verify_robust_junta.py` (-ISB, -ISBO): `STATUS: PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25657079](https://doi.org/10.5281/zenodo.25657079) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25619655](https://doi.org/10.5281/zenodo.25619655) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615690](https://doi.org/10.5281/zenodo.25615690) |

## Cite

```bibtex
@misc{jung25615689,
  author = {Jung, Henry Chan},
  title = {A Distribution-Swap Corollary for Non-Adaptive Distribution-Robust k-Junta Testing},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25657079}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
