# Classification of Strongly Regular Graphs with lambda in 0, 1, 2 Separating Li's Quantum Zero-Error Bound from the Lovasz Theta Function

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-18 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25367936](https://doi.org/10.5281/zenodo.25367936) · [All versions: 10.5281/zenodo.25333394](https://doi.org/10.5281/zenodo.25333394) · [Zenodo record](https://zenodo.org/records/25367936)

**Keywords:** strongly regular graphs, Lovasz theta function, entanglement-assisted Shannon capacity, Krein conditions, Bondarenko-Radchenko graph, Games graph, negative Latin square graphs, B2AGI, Transoperability, Theory of Transoperability, ToT, Lov\'asz theta function

## Abstract

Yinan Li (arXiv:2612.15316v1, December 2026) introduced an explicit spectral upper bound O(G) on the entanglement-assisted Shannon capacity Θ_(EA)(G), proving that Θ_(EA)(G) can be strictly smaller than the Lovász theta function ϑ(G) for the McLaughlin graph and the point graphs of Q⁻(5, q). We determine all feasible primitive strongly regular parameter sets with λ ∈ {0, 1, 2} satisfying Φ_(G)(−1/r) < ϑ(G). Every such parameter set lies in the unified one-parameter locus srg(N², r(N + 1), λ, r(r + 1)) with N = r² + 3r − λ, together with a single sporadic Krein-tight graph at λ = 2. Specifically: (i) for λ = 0, the numerical separator locus is Kre(r) for r ≥ 3; Kre(3) is excluded by known nonexistence and Kre(4) = srg(784,116, 0, 20) is the smallest remaining open candidate (none of the seven known primitive triangle-free strongly regular graphs separate); (ii) for λ = 1, combined with the classification of Bondarenko and Radchenko (2013), the Games graph srg(729,112, 1, 20) is the unique λ = 1 strongly regular graph separating Φ_(G)(−1/r) < ϑ(G); and (iii) for λ = 2, the feasible separators are precisely Q⁻(5, 3) = srg(112, 30, 2, 10) together with the negative Latin square family NL_(r)(r² + 3r − 2) for r ≥ 5, whose separation ratio attains its unique global minimum at r = 9 (259210/272473) and satisfies a non-Paley divisibility obstruction for all r ≥ 4. All algebraic identities, finite scans, and polynomial positivity certificates are verified by an exact-rational pure-Python script included in the companion archive, alongside a Lean 4 formalization file.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_classification-strongly-regular-graphs-lambda-0.pdf](Jung_2026_classification-strongly-regular-graphs-lambda-0.pdf) | 141,472 | `ec198f52aa1657b5e3077d01144100b18d6b135f908b0de551d0cd0e41114466` | [Zenodo](https://zenodo.org/records/25367936/files/Jung_2026_classification-strongly-regular-graphs-lambda-0.pdf?download=1) |
| classification-strongly-regular-graphs-lambda-0-reproduction-1.0.2.zip | 161,827 | `8d0f0f608bfca77463908a380181fd2ecfc8261a688079d1486dc8fb5c9b175a` | [Zenodo](https://zenodo.org/records/25367936/files/classification-strongly-regular-graphs-lambda-0-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SrgLiSpectralClassification.lean`: `'SrgLiSpectralClassification.lam2_non_paley_obstruction' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_srg_li2612_lambda012.py` (-ISB, -ISBO): `  AST_HYGIENE=CLEAN`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-18 | [10.5281/zenodo.25367936](https://doi.org/10.5281/zenodo.25367936) |
| 1.0.1 | 2026-12-18 | [10.5281/zenodo.25350684](https://doi.org/10.5281/zenodo.25350684) |
| 1.0.0 | 2026-12-18 | [10.5281/zenodo.25333395](https://doi.org/10.5281/zenodo.25333395) |

## Cite

```bibtex
@misc{jung25333394,
  author = {Jung, Henry Chan},
  title = {Classification of Strongly Regular Graphs with lambda in 0, 1, 2 Separating Li's Quantum Zero-Error Bound from the Lovasz Theta Function},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25367936}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
