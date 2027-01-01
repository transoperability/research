# Exact Shadow-Bound Refinements and Proof Verification for Approximate k-Uniform Quantum States

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25746887](https://doi.org/10.5281/zenodo.25746887) · [All versions: 10.5281/zenodo.25574656](https://doi.org/10.5281/zenodo.25574656) · [Zenodo record](https://zenodo.org/records/25746887)

**Keywords:** approximate k-uniform quantum states, shadow inequalities, exact integer verification, Lean 4, linear programming denominator, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We present an exact-integer verification and analytic refinement of shadow-inequality bounds for approximate k-uniform n-qudit states of local dimension q, targeting Ning, Shi, Zhang, and Ling (arXiv:2612.31922v1, submitted December 19, 2026). We keep this study strictly separated from the sibling Scott-type work arXiv:2612.27314. Four results are established using pure-integer arithmetic, one complete analytic proof (the gate-conditional odd-k refinement), finite exact sweeps, and a conditional algebraic repair, paired with a standalone pure-Init Lean 4 file (not machine-checked; textually audited for zero sorry/admit/axiom). First, we give a complete all-odd-k hand proof showing that at the even index i = k − 1 (with n ≥ 2k, C_(k − 2)(n, k − 1, q) > 0, and the even-i bound α_(k − 1, r) ≤ C(n − r, k − 1 − r)), the LP denominator M_(k − 1) improves on the crude denominator C(n, k − 1) at the same index i = k − 1 via the exact per-term identity C(n-r,k-1-r)C(n,r)/C(k,r) = (k-r)/(k)C(n,k-1), guaranteeing a same-index factor of at least k/(k − 1) (and witnessed factor k when r^(*) = k − 1 dominates with α_(k − 1, k − 1) = 1), with exact same-index ratios up to 47 at (3, 99, 47) and (4, 97, 47) and 2565/58 ≈ 44.22 at (2,100, 45). We explicitly distinguish this same-index refinement from beating b_(k) (Theorem IV.1 at i = k): the flagship witnesses do not beat b_(k) (e.g. b₄/b₅ = 15/23 at (2, 10, 5)), and within n ≤ 60 the inequality b_(k − 1) > b_(k) holds in 115/117 (q = 2), 34/40 (q = 3), and 2/7 (q = 4) cases. Second, for even k, optimizing over smaller even shadow indices i < k (sweep n ≤ 60, positivity gate C_(i − 1)(n, i, q) > 0) yields the first crossover at (q, n, k) = (2, 20, 10), where i^(*) = 8 beats i = 10 by 16335/16103, improving 90 cases for q = 2 and 15 cases for q = 3 (and 0 for q = 4) against both Theorem IV.1@k and LP@k. Third, conditional on the printed form of the Lemma V.7 proof step (pp. 18–19, following Eqs. (50) and (52); verbatim wording to be confirmed against the source), we identify a missing 1/(i + 1) step: the unnormalized combination −(q − 2)i + (4q − 2) falls strictly below 3q for all q ≥ 3 and i ≥ 2, whereas restoring the divisor i + 1 yields -(q-2)(i)/(i+1) + (4q-2) = 3q + (q-2)/(i+1) > 3q for q ≥ 3 (and exact equality 6 = 3q for q = 2). The conclusion of Lemma V.7 holds in all 242/242 independently tested tuples, even though 4q − 2 − (q − 2)i < 0 in 55 cases. Fourth, we independently reproduce Ning et al.’s all-n exception sets {4, 8, 21, 38} for q = 4 (Lemma V.2, cross-checked by direct series expansion) and {4, 9, 23, 37, 51} for q = 3 (Lemma IV.4, verified via the Eq. (50) recurrence evaluator), and run a sign audit across all 1 ≤ i ≤ k.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-shadow-bound-refinements-proof-verification-reproduction-1.0.5.zip |  | `86674ecaf2b9c9a4edb4ab967073e90ec53fc72266868464986516fab22d4c15` | [Zenodo](https://zenodo.org/records/25746887/files/exact-shadow-bound-refinements-proof-verification-reproduction-1.0.5.zip?download=1) |
| Jung_2026_exact-shadow-bound-refinements-proof-verification.pdf |  | `2eb9d5ad0efa4a0479497451eb8b1e8c6d0388457b9b31da007801412a4a5824` | [Zenodo](https://zenodo.org/records/25746887/files/Jung_2026_exact-shadow-bound-refinements-proof-verification.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `KUniformShadowBounds.lean`: `'KUniformShadowBounds.thm4_flagship_odd_and_even_k_witnesses' does not depend on any axioms`
- `check_series_product.py` (-ISB, -ISBO): `Lemma V.7 cases tested: 242  min C_{i+1}(n,i+2,q)/C_i(n,i,q) *1e6 = (40517857, 2, 16, 6)  cases where printed factor 4q-`
- `verify_kuniform_shadow.py` (-ISB, -ISBO): `SUMMARY | 26/26 ALL_PASS | RC=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25746887](https://doi.org/10.5281/zenodo.25746887) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25624922](https://doi.org/10.5281/zenodo.25624922) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25619584](https://doi.org/10.5281/zenodo.25619584) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618223](https://doi.org/10.5281/zenodo.25618223) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25610303](https://doi.org/10.5281/zenodo.25610303) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25574657](https://doi.org/10.5281/zenodo.25574657) |

## Cite

```bibtex
@misc{jung25574656,
  author = {Jung, Henry Chan},
  title = {Exact Shadow-Bound Refinements and Proof Verification for Approximate k-Uniform Quantum States},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25746887}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
