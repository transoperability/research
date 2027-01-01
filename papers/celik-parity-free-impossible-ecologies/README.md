# Parity-Free Impossibility of Stable Coexistence in Permuted M-Matrix Ecologies

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25772116](https://doi.org/10.5281/zenodo.25772116) · [All versions: 10.5281/zenodo.25554119](https://doi.org/10.5281/zenodo.25554119) · [Zenodo record](https://zenodo.org/records/25772116)

**Keywords:** Lotka-Volterra dynamics, impossible ecologies, M-matrix, Hurwitz stability, evolutionary game theory, B2AGI, Transoperability, Theory of Transoperability, ToT, $M$-matrix, ToT.\normalsize

## Abstract

In the classification of impossible ecological interaction networks for generalized Lotka–Volterra (GLV) dynamics ẋ = diag (x)(a − Bx), Çelik, Isoldi, Portakal, and Zucal (arXiv:2609.09286v1, 2026) prove that networks consisting of an odd number k of disjoint obligate prey–predator cycles with inner competition cannot admit a feasible locally asymptotically stable equilibrium (Theorem 3.4), and that an obligate mutualistic pair competing against an even number k of such cycles is likewise impossible (Theorem 3.7). Their proof forms the strictly row-diagonally dominant Z-matrix N = −MP, where M = Bdiag (x^(⋆)) and P permutes the unique negative entry of each row onto the diagonal, and then inspects only the sign of det (M), forcing a parity restriction on k. We observe that the same matrix N yields a four-line parity-free obstruction. Because N is a nonsingular M-matrix, N⁻¹ ≥ 0 entrywise (Proposition 2.4 of arXiv:2609.09286v1), so M⁻¹ = −PN⁻¹ ≤ 0 entrywise and therefore tr (M⁻¹) ≤ 0. Yet local asymptotic stability of x^(⋆) > 0, after the standard ε-perturbation of Proposition 2.1 of arXiv:2609.09286v1 that makes the Jacobian Hurwitz within the same sign pattern, forces tr (M_(ε)⁻¹) > 0 for the perturbed matrix, a contradiction in which the parity of k never enters. Consequently, every fixed-point-free permutation (derangement) ecology sign pattern with b_(ii) > 0 and a_(i) < 0 is impossible for all k ≥ 1—removing the odd-k restriction of Theorem 3.4 and the even-k restriction of Theorem 3.7, and covering arbitrary mixtures of obligate mutualistic 2-cycles and obligate prey–predator cycles of length ≥ 3. Via Theorem 4.19 of arXiv:2609.09286v1, these newly excluded even-k ecology sign patterns yield nonempty open classes of symmetric two-player games with no totally mixed evolutionarily stable strategy (ESS), illustrated by explicit 7 × 7, 8 × 8, and 9 × 9 games. We certify sharpness of both core hypotheses via exact 3 × 3 Routh–Hurwitz stable witnesses, record fixed-point (Allee) and a_(i) = 0 boundary extensions explicitly labeled outside the strict ecology sign pattern (without ESS claims), and explicitly mark Theorems 3.5 and 3.6 (a₁ > 0) as outside this proof’s scope. Within our found-range sweep of five named sources (documented in Section 1), we found no prior art for this inverse-trace parity removal on this sign pattern.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| celik-parity-free-impossible-ecologies-reproduction-1.0.4.zip |  | `d80c5a1b8a6599e08d9f5b6cd083057191731f5532d98521a5279228b622ca21` | [Zenodo](https://zenodo.org/records/25772116/files/celik-parity-free-impossible-ecologies-reproduction-1.0.4.zip?download=1) |
| Jung_2026_celik-parity-free-impossible-ecologies.pdf |  | `88dfb100a069a14dc2ef39d4f60eba4bf4d0da494aa4f2d18689b56ef90e7899` | [Zenodo](https://zenodo.org/records/25772116/files/Jung_2026_celik-parity-free-impossible-ecologies.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ParityFreeEcoMMatrixTrace.lean`: `'Flag3EcoMMatrixTrace702.witness_irreducible_boundary_a0_zero' depends on axioms: [propext]`
- `verify_parity_free_eco.c` (-O0, -O3): `C99_FNV1A_64=eb8b55cd8657190e`
- `verify_parity_free_eco_6zero.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=b91fd30ec90e2e55`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25772116](https://doi.org/10.5281/zenodo.25772116) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25762386](https://doi.org/10.5281/zenodo.25762386) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25751450](https://doi.org/10.5281/zenodo.25751450) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25613827](https://doi.org/10.5281/zenodo.25613827) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25554120](https://doi.org/10.5281/zenodo.25554120) |

## Cite

```bibtex
@misc{jung25554119,
  author = {Jung, Henry Chan},
  title = {Parity-Free Impossibility of Stable Coexistence in Permuted M-Matrix Ecologies},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25772116}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
