# Delsarte-Type Linear-Programming Lower Bounds and Barrier Ordering for Permutation-Invariant Qubit Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25607879](https://doi.org/10.5281/zenodo.25607879) · [All versions: 10.5281/zenodo.25579294](https://doi.org/10.5281/zenodo.25579294) · [Zenodo record](https://zenodo.org/records/25607879)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, delsarte-type linear-programming lower bounds, barrier ordering, permutation-invariant qubit codes

## Abstract

We record exact Delsarte-type linear-programming (LP) certificates for K-dimensional permutation-invariant (PI) qubit codes correcting t errors (distance d = 2t + 1), relative to Barg’s bound liminf_(t → ∞)n_(min)(K, t)/t² ≥ K (arXiv:2612.37222v1), Zhang–Chen (arXiv:2612.00683v1), and van Meer et al. (arXiv:2612.19024v1). We also explicitly note an earlier preprint by Xiang (Zenodo 25005424, 9 Dec. 2026) claiming 11d(d + 1) < 20n (liminf n/t² ≥ 2.2 at K = 2) with the same constant (√(3)/π)d^2; we do not verify or refute Xiang’s claim here and instead present self-contained, exactly checkable rational/integer certificates. Asymptotic certificates. Using an explicit discrete Racah-transform Farkas criterion together with integer Bernstein polynomials verified over 24 subintervals (8 per certificate, 768 positive integer entries), we record certificates at c₂ = 2.19, c₃ = 3.18, and c₄ = 4.20 for K ∈ {2, 3, 4}. Exact rational bracketing verifies that each c_(K) lies strictly below the hexagonal-lattice A₂ barrier constant (2√(3)/π)K (2.20531558… for K = 2, of which 2.19 reaches 99.31%). The asymptotic gap [2.19, 4] for K = 2 against Ouyang’s construction n = (2t + 1)² (and Aydin–Alekseyev–Barg’s family 4t² + 2t + 1), as well as a uniform constant strictly above K for all K ≥ 5, remain open. Finite-length single-length certificates. At individual blocklengths, four explicit integer dual vectors h certify that no PI qubit code exists for (K, t, n) ∈ {(2, 2, 17), (2, 3, 31), (3, 1, 11), (3, 2, 26)}. Because PI-code existence is not assumed monotone in n, each certificate rules out only its stated single length n and does not exclude shorter lengths such as n = 16 for (2, 2) or n = 29, 30 for (2, 3).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_pi-quantum-delsarte-lp.pdf](Jung_2026_pi-quantum-delsarte-lp.pdf) | 106,461 | `ddc7323e05414ab15341fea8c5416e7de252dd863412b5181df5c8ab6d1f74c4` | [Zenodo](https://zenodo.org/records/25607879/files/Jung_2026_pi-quantum-delsarte-lp.pdf?download=1) |
| pi-quantum-delsarte-lp-reproduction-1.0.1.zip | 132,930 | `286bab314a5733f57cfdeb1bd9295c7a17dbc68d427a2835a675525769cce5e4` | [Zenodo](https://zenodo.org/records/25607879/files/pi-quantum-delsarte-lp-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `pi_quantum_delsarte_proof.lean`: `'BargPIQuantumDelsarte.thm12_hexagonal_lattice_A2_ceiling_ordering' does not depend on any axioms`
- `verify_pi_quantum_delsarte_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `verify_pi_quantum_delsarte.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25607879](https://doi.org/10.5281/zenodo.25607879) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579295](https://doi.org/10.5281/zenodo.25579295) |

## Cite

```bibtex
@misc{jung25579294,
  author = {Jung, Henry Chan},
  title = {Delsarte-Type Linear-Programming Lower Bounds and Barrier Ordering for Permutation-Invariant Qubit Codes},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25607879}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
