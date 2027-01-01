# Exact Swap-Envy Extremals and Supercritical Balanced Fair Division Beyond the q = 2t + 1 Threshold

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25616876](https://doi.org/10.5281/zenodo.25616876) · [All versions: 10.5281/zenodo.25616875](https://doi.org/10.5281/zenodo.25616875) · [Zenodo record](https://zenodo.org/records/25616876)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact swap-envy extremals, supercritical balanced fair division, threshold

## Abstract

Cookson, de Raaij, Dupré la Tour, and Shah (arXiv:2612.29275v1, 2026, Theorem 4) established that balanced t-swap-envy-free (t-swapEF) allocations of indivisible items under arbitrary valuations exist for every number of agents n when q ≤ 2t, whereas universal existence fails for all sufficiently large n starting at the threshold q = 2t + 1 (and hence for q ≥ 2t + 2). In the supercritical regime q ≥ 2t + 2, this raises the extremal question of how many ordered (q, q)-splits of a 2q-item pool can be t-swap-blocked for a single valuation—denoted M(q, t)—and for which finite agent counts n balanced t-swapEF allocations still necessarily exist. We resolve the boundary supercritical layer q = 2t + 2 completely by proving the exact formula M(2t + 2, t) = 2t + 3 for every integer t ≥ 1. The proof reduces the problem to cross-(t + 1)-intersecting families (ℱ, 𝒢) in C([2q], q) with |G| ≥ (1)/(2)C(2q,q), applies left-shifting, and eliminates all non-clique shifted families through two exact closed-form binomial identities: a complement-pairing deficit 2C(2t, t)² − C(2t, t + 1)² > 0 outside the union of the two dual (2t + 3)-cliques, and a half-space gain–loss identity inside their union. Combining M(2t + 2, t) = 2t + 3 with the Lopsided Lovász Local Lemma yields balanced t-swapEF existence at q = 2t + 2 for n = Ω(16^(t)/t^(3/2)) agents—a quadratic exponential improvement over the union-bound scaling Θ(4^(t)/t^(3/4))—certifying n ≤ 4, 13,133, 1,546, 19,132 for t = 1, 2, 3, 4, 5. At the next layer q = 2t + 3, we show that naive clique/star optimality breaks down for every t ≥ 1: the Frankl odd-majority ball achieves (2t + 3)² + 1 blocked splits, strictly exceeding the (2t + 1)-star size C(2t + 5, 2) by 2t² + 3t > 0. Exhaustive shifted-family search certifies the exact value M(5, 1) = 26 (against star size 21), yielding 1-swapEF existence at q = 5 for all n ≤ 3. Finally, we establish two general upper bounds across the entire supercritical regime q ≥ 2t + 2: a pointwise antipodal Katona circle bound M(q,t) ≤ ⌊ (q-2t)/(2q)C(2q,q)⌋ and a sharper Haemers spectral ratio bound on the distance-[1, t] Johnson graph using exact integer Eberlein polynomial eigenvalues. Every exact identity, shifted-family certification, and threshold is verified by a self-contained, zero-float Python 3.9+ script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| balanced-swapef-beyond-threshold-reproduction-1.0.0.zip | 158,600 | `5bdaaa0d0f9ed74204832d434fac9554e35120a32a3facdb83f199cf82c51002` | [Zenodo](https://zenodo.org/records/25616876/files/balanced-swapef-beyond-threshold-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_balanced-swapef-beyond-threshold.pdf](Jung_2026_balanced-swapef-beyond-threshold.pdf) | 139,452 | `a6e4dce8950515676003bf1e4fb07e56e52ab67578f8da0d94014d7d9cdde193` | [Zenodo](https://zenodo.org/records/25616876/files/Jung_2026_balanced-swapef-beyond-threshold.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_swapef_beyond_threshold.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: 7/7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616876](https://doi.org/10.5281/zenodo.25616876) |

## Cite

```bibtex
@misc{jung25616875,
  author = {Jung, Henry Chan},
  title = {Exact Swap-Envy Extremals and Supercritical Balanced Fair Division Beyond the q = 2t + 1 Threshold},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25616876}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
