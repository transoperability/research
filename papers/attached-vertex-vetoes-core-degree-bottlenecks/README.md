# Attached-Vertex Vetoes, Core-Degree Bottlenecks, and Exact ILP Optimality in Multi-Bridge Coalition Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25498864](https://doi.org/10.5281/zenodo.25498864) · [All versions: 10.5281/zenodo.25395703](https://doi.org/10.5281/zenodo.25395703) · [Zenodo record](https://zenodo.org/records/25498864)

**Keywords:** hedonic games, average equal treatment, strict core, multi-bridge stabilization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answer. For any d-regular module M of size t in an N-vertex average-degree-equalized coalition game (V = C ⊔ M), attached-vertex vetoes can never lower the minimum stabilizing bridge count k_(min)^(multi)(M, C) below the unattached-vertex integer linear programming optimum k_(ILP)(M, N):= min {∑_(u ∈ M)b(u): B^(nbr)(y) ≥ b^(*)(N, t, d) for all y ∉ supp(b)}. Every unattached vertex y ∉ supp(b) has zero external core degree sum, so k_(min)^(multi)(M, C) ≥ k_(ILP)(M, N) holds universally for every core C. Conversely, on sparse cores, attached vertices can fail to veto peeling and force k_(min)^(multi)(M, C) > k_(ILP)(M, N) (e.g. k_(min)^(multi)(K_(2, 2, 2), P₇) = 4 > 3 = k_(ILP)), whereas cores with sufficiently large vertex degrees (K_(1, 6) or K₇) veto all attached vertices and achieve exact equality k_(min)^(multi)(M, C) = k_(ILP)(M, N) = 3. Method. We derive a unified payoff-gap identity valid for both attached and unattached vertices of M and pair it with exhaustive ILP and core-wiring enumeration. Verification. Exact rational verification in Python (fractions.Fraction, zero floating-point arithmetic, zero division operators) confirms 36 identity checks, 248 exhaustive ILP and core-wiring checks on K_(2, 2, 2) (N = 13), 17 module-degree checks on P₁₉ + C₆, P₁₉ + K_(3, 3), and K_(1, 18) + K_(3, 3) (N = 25), and 2 negative controls with zero dual-mode (-I -B vs. -I -B -O) discrepancy. Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, average equal treatment, strict core, multi-bridge stabilization.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| attached-vertex-vetoes-core-degree-bottlenecks-reproduction-1.0.1.zip |  | `ee183f2ba4e278217f61c00b0c73f7bc903f0e1a7d4c121a5f94f0bc34363846` | [Zenodo](https://zenodo.org/records/25498864/files/attached-vertex-vetoes-core-degree-bottlenecks-reproduction-1.0.1.zip?download=1) |
| Jung_2026_attached-vertex-vetoes-core-degree-bottlenecks.pdf |  | `5dd332d1c694a561019d1acf225d53f8fc8f905d7ab0fee41c298000e546e58a` | [Zenodo](https://zenodo.org/records/25498864/files/Jung_2026_attached-vertex-vetoes-core-degree-bottlenecks.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_attached_veto_ilp.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_attached_veto_ilp.py` (-ISB, -ISBO): `THM1_CHECKS=36 THM2_CHECKS=248 THM3_CHECKS=17 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25498864](https://doi.org/10.5281/zenodo.25498864) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25395704](https://doi.org/10.5281/zenodo.25395704) |

## Cite

```bibtex
@misc{jung25395703,
  author = {Jung, Henry Chan},
  title = {Attached-Vertex Vetoes, Core-Degree Bottlenecks, and Exact ILP Optimality in Multi-Bridge Coalition Games},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25498864}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
