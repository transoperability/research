# Exact Capacity and Minimum Support for Binary Direct-Product Universality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-30 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25771924](https://doi.org/10.5281/zenodo.25771924) · [All versions: 10.5281/zenodo.25771923](https://doi.org/10.5281/zenodo.25771923) · [Zenodo record](https://zenodo.org/records/25771924)

**Keywords:** binary direct-product universality, minimum wiring support, involution threshold, difference dimension, alternating group generation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Castronuovo, Dennunzio, and Margara (arXiv:2612.37473v1, 2026) established the exact capacity and single-transposition universality of layered direct-product architectures for every non-binary alphabet (m ≥ 3, d ≥ 2), and left the binary alphabet m = 2 open. Here we settle the binary capacity, exact minimum support at capacity, and an explicit O(nlog n) constructive depth bound: 1. Binary capacity dichotomy: For d = 2, universality holds if and only if n ≤ 2 (strictly below the non-binary formula). For every d ≥ 3, universality holds if and only if n ≤ 2^(d − 1) + 1. 2. Exact minimum support at capacity (d ≥ 3): Every universal wiring permutation P at capacity satisfies d = diff-dim (P) ≤ card (supp (P)) − c(P), where c(P) counts non-trivial cycles. Hence B_(min)(d, 2) = d + 1 (attained by a (d + 1)-cycle P_(d)) and the minimum involution support is B_(min)^(inv)(d, 2) = 2d (attained by a d-transposition involution J_(d)). Sub-capacity minimum support remains open. 3. Depth bracket at capacity: Layer counting gives 𝒟_(d)(n, 2, B) ≥ (n − 1)/3 for d ≥ 3 and B ≤ 2^(d), while the involution J_(d) yields 𝒟_(d)(n, 2, B) ≤ 1812(4d + 5)(n − 1) + n = O(nlog n) for d ≥ 4 and B ≥ 2d. No Θ-optimality is claimed for binary depth. All three results are proved analytically for the stated d-ranges and checked by synchronized Python 3, ISO C99, and pure Init Lean 4.35.0 verifiers on the small dimensions stated.

Open question. Open: (1) Closing the Θ(log n) gap between Ω(n) and O(nlog n) for binary depth at capacity n = 2^(d − 1) + 1 (even for B = Θ(2^(d))); (2) determining whether singular layers enable support B < d + 1 in the sub-capacity regime n ≤ 2^(d − 1); and (3) the joint-growth (m, d) regime noted in Section 7 of [cited in the paper]. Start here: Reproduce the capacity baseline with python3 -I -B verify_castronuovo_dennunzio_margara_2612_37473_binary_wiring.py then for sub-capacity support test d = 4, n = 8 = 2^(d − 1) with singular layers allowed inside bijection programs and B …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-capacity-minimum-support-binary-direct.pdf |  | `ca7982d93aa8da8dc083a74e1eb4ecc5a9e85c17ce5f9a1e3cf1967c5cec4c68` | [Zenodo](https://zenodo.org/records/25771924/files/Jung_2026_exact-capacity-minimum-support-binary-direct.pdf?download=1) |
| exact-capacity-minimum-support-binary-direct-reproduction-1.0.1.zip |  | `2529733511d898d97795d3f90a16896a565623cefd06264f700fdfb2a5a91de7` | [Zenodo](https://zenodo.org/records/25771924/files/exact-capacity-minimum-support-binary-direct-reproduction-1.0.1.zip?download=1) |

## Machine check before release

- `verify_castronuovo_dennunzio_margara_2612_37473_binary_wiring.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_castronuovo_dennunzio_margara_2612_37473_binary_wiring.lean`: `'BinaryWiring261237473.thm16_Jd_10use_3cycle_and_e4_d5' depends on axioms: [propext]`
- `verify_castronuovo_dennunzio_margara_2612_37473_binary_wiring.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25771924](https://doi.org/10.5281/zenodo.25771924) |

## Cite

```bibtex
@misc{jung25771923,
  author = {Jung, Henry Chan},
  title = {Exact Capacity and Minimum Support for Binary Direct-Product Universality},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25771924}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
