# Lowering the Existence Threshold for OA(3,5,v): New Seeds for Incomplete Transversal Designs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25657975](https://doi.org/10.5281/zenodo.25657975) · [All versions: 10.5281/zenodo.25657974](https://doi.org/10.5281/zenodo.25657974) · [Zenodo record](https://zenodo.org/records/25657975)

**Keywords:** orthogonal arrays, incomplete transversal designs, strength 3, cyclic subspace, coset families, exact verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on the seed construction (Lemma 4.1), batch-splitting lemma (Lemma A.2), and computer-assisted threshold (Proposition A.1) of Zhang and Cao (arXiv:2612.40199v1, December 24, 2026), we construct and directly verify 47 new incomplete transversal design seeds—30 zero-orbit coset unions across q ∈ {19, 31, 59, 71, 79,139}, 14 one-orbit alternating-arc seeds across q ∈ {59, 71, 79}, and 3 one-hole seeds (ITD^(*)(3, 5; 72, 1), ITD^(*)(3, 5; 80, 1), and an alternative ITD^(*)(3, 5; 60, 1))—each built in full and checked across all 10 column triples. Extending Lemma A.2 to q ∈ {59, 71, 79} with our verified seed sets S₅₉ = {1, 12, 29}, S₇₁ = {1, 9, 11, 16, 17, 20, 35}, and S₇₉ = {1, 10, 12, 13, 15, 16, 18, 19, 23, 25, 26, 39} lowers the computer-assisted existence threshold for OA(3, 5, v) from 160,677,359 to 35,472,155, conditional on Proposition A.1 for v ≥ 160,677,359. Across the new interval [35,472,158,160,677,358] of orders v ≡ 2 (mod 4) (31,301,301 orders, of which 1,534,738 already follow from Theorems 1.1–1.2 of Zhang and Cao), our sieve uses zero external weight tables and leaves 0 orders uncovered. Below 35,472,155, the only orders in [33,000,002, 35,472,154] not covered by these certificates are 35,472,154 (where 35,472,154/2 = 17,736,077 is prime), 33,610,298, 33,610,286, and 33,610,274. We also establish algebraic midpoint and spread identities modulo c² + c − 1 showing that no zero-orbit cyclic ITD^(*)(3, 5; q + 1, 1) exists for q ≡ 11, 19 (mod 20) (q ≠ 5), and confirm by exhaustive search that within the ±-paired P-developed scheme, q = 59 is the least such prime admitting a solution.

Open question. Below 35,472,155, the congruence class v ≡ 2 (mod 4) remains open in general; within [33,000,002, 35,472,154] exactly four orders are not covered by these certificates: 35,472,154, 33,610,298, 33,610,286, and 33,610,274.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_oa35-threshold-35472155.pdf |  | `0087f581edb71519992b646e7369c4f5ce760d02ed0dec44fc82d929a2604b78` | [Zenodo](https://zenodo.org/records/25657975/files/Jung_2026_oa35-threshold-35472155.pdf?download=1) |
| oa35-threshold-35472155-reproduction-1.0.0.zip |  | `00fe002f83cc3d2ab089ae1ea38183f611056cf12841b9984fbb4f1c6f6c45b0` | [Zenodo](https://zenodo.org/records/25657975/files/oa35-threshold-35472155-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_zhang_cao_oa35_multi_modulus_c99.c` (-O0, -O3): `STATUS=ALL_PASS`
- `zhang_cao_oa35_multi_modulus.lean`: `'ZhangCaoOA35.T10_batch_splitting_arithmetic' depends on axioms: [propext, Quot.sound]`
- `itd_direct_check.py` (-IB, -IBO): `ALL_PASS`
- `obstruction_check.py` (-IB, -IBO): `H=[None, 1, 0, 0, 58] orbits=[(10, 26, 17), (4, 17, 38), (8, 45, 27)] found=1`
- `threshold_check.py` (-IB, -IBO): `already covered by printed Theorem 1.1 / 1.2 families: 1534738 ; not covered by them: 29766563`
- `verify_zhang_cao_oa35_multi_modulus.py` (-IB, -IBO): `STATUS=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25657975](https://doi.org/10.5281/zenodo.25657975) |

## Cite

```bibtex
@misc{jung25657974,
  author = {Jung, Henry Chan},
  title = {Lowering the Existence Threshold for OA(3,5,v): New Seeds for Incomplete Transversal Designs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25657975}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
