# Length Bounds for Cyclic Locally Repairable Codes with Invariant Repair Groups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25821437](https://doi.org/10.5281/zenodo.25821437) · [All versions: 10.5281/zenodo.25821436](https://doi.org/10.5281/zenodo.25821436) · [Zenodo record](https://zenodo.org/records/25821437)

**Keywords:** cyclic locally repairable codes, Singleton-optimal LRC, invariant repair groups, Sophie Germain identity, syndrome packing, cyclotomic index, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

This paper is a non-duplicative companion to our earlier manuscript on Weijun Fang and Hao Zhang’s How Long Can Cyclic Singleton-Optimal Locally Repairable Codes Be? (arXiv:2612.45106v1, December 28, 2026; cs.IT), in preparation separately, which treated the even-r ≥ d shift-gcd obstruction, W₋ MDS-arc O_(r)(q²) bounds, e = 4 subfield-norm collapse, and (7, 4) O(q^(3/2)). Here we add three contributions, all under the explicit hypothesis of cyclically invariant repair groups R_(i) = i + ⟨ℓ⟩ (n = (r + 1)ℓ), which by Cai–Schwartz (2023) is automatic only when n > r(2r + 1) + d − 1 and is therefore an explicit assumption below that threshold (notably n ≤ 28 for (d, r) = (8, 3)): (1) for (d, r) = (8, 3) and every prime power q ≡ 3 (mod 4), we prove complete collapse of Branch 2 (n ∣ q² − 1 ⟹ n ∣ 2(q + 1)), universal refutation of n = 2(q² + 1) (J = 1) via an exact Sophie Germain quadratic character sum giving n ≤ 2(q² + 1)/5 on Branch 1, and complete linear closure n ∣ 2(q + 1) whenever (q² + 1)/2 is prime (leaving composite (q² + 1)/2 Branch 1 existence as Open Question 1); (2) for prime-shifted distances d = p₀ + 2 (p₀ odd prime, r ≥ d, n ∤ q − 1), we establish explicit non-asymptotic projective syndrome-packing and cyclotomic index bounds (q ≥ 3 for p₀ = 4s + 1, separating the trivial regime ℓ < s, with O_(r)(⋅) denoting fixed r as q → ∞), matching general non-cyclic LRC exponents (Guruswami–Xing–Yuan 2019; Xing–Yuan 2019) while improving Fang–Zhang’s general cyclotomic bound O(q^(p₀ − 1)) and yielding J ≥ 15q − 25 at d = 7, r = 10, q ≥ 3; and (3) we unfold the complete deg D = 1 boundary proof at odd prime d = r + 1 ≥ 5 (a = 0, b = r − 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_length-bounds-cyclic-locally-repairable-codes.pdf |  | `2e59b19afd715bf4dff79c554b6342048eb7d73397e607e1cc729c33724eee15` | [Zenodo](https://zenodo.org/records/25821437/files/Jung_2026_length-bounds-cyclic-locally-repairable-codes.pdf?download=1) |
| length-bounds-cyclic-locally-repairable-codes-reproduction-1.0.0.zip |  | `dbf440e65de188ef4901184fc06e78dd2563a980938391489432e40d6361938f` | [Zenodo](https://zenodo.org/records/25821437/files/length-bounds-cyclic-locally-repairable-codes-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `CyclicLrcBounds83.lean`: `'CyclicLrcBounds83.thm20_syndrome_packing_d9_vs_general' does not depend on any axioms`
- `verify_cyclic_lrc_bounds_83.c` (-O0, -O3): `PASS_ALL CHECKS=361 BRANCH1_SG=51 BRANCH2_CF=12 SHIFT_GCD=7 SYNDROME_PACK=291`
- `verify_cyclic_lrc_bounds_83.py` (-ISB, -ISBO): `PASS_ALL CHECKS=361 BRANCH1_SG=51 BRANCH2_CF=12 SHIFT_GCD=7 SYNDROME_PACK=291`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821437](https://doi.org/10.5281/zenodo.25821437) |

## Cite

```bibtex
@misc{jung25821436,
  author = {Jung, Henry Chan},
  title = {Length Bounds for Cyclic Locally Repairable Codes with Invariant Repair Groups},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821437}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
