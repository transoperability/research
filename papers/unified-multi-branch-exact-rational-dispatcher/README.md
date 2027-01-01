# A Unified Multi-Branch Exact Rational Dispatcher with Contact Guards and Semiconvergent Certificates for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25876748](https://doi.org/10.5281/zenodo.25876748) · [All versions: 10.5281/zenodo.25417825](https://doi.org/10.5281/zenodo.25417825) · [Zenodo record](https://zenodo.org/records/25876748)

**Keywords:** Mean-MAD-variance, third central moment, contact guards, semiconvergents, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Exact certification of bounded-support mean–MAD–variance third-moment envelopes relies on a hierarchy of regime boundaries: the Cauchy–Schwarz floor v = d², the right-endpoint two-point cap v = v_(2pt)^(R), the edge quadratic P(v) = 0, and the left-support contact guard D < S_(L)². Evaluating an interior formula outside its guarded domain—notably when D > S_(L)²—silently invalidates the bound. Here we assemble the preceding radical-free bounds and contact guards into a total, mutually exclusive exact rational dispatcher on L∈(0,(1)/(2)], d ∈ (0, 2LR) (with L>(1)/(2) handled by reflection X ↦ 1 − X, exchanging endpoints and negating μ₃). Using S_(L) = R² + 4LR − 2d > R² > 0 and D(v_(2pt)^(R)) = A², we prove that three previously listed guards are unreachable, leaving 11 reachable classes (plus reflection routing). We verify exact two-point moments, contact witnesses for EXACT_LEFT_CONTACT and EXACT_EDGE_CONTACT, and componentwise denominator-minimal enclosing pairs (ℓ^(*), u^(*)) ⊂ (A, U) across all 924/924 certified interior points of the 1,230-point sweep (L≤(1)/(2)) with zero floats or square roots.

Open question. Exact rational certificates for LEFT_CLIPPED and BELOW_EDGE_INTERIOR_2PT: Extending Step 5 to emit optimal brackets on those regimes remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_unified-multi-branch-exact-rational-dispatcher.pdf](Jung_2026_unified-multi-branch-exact-rational-dispatcher.pdf) | 155,945 | `a49810fe988aeb406278976475fa5fc25d67d26c95446f9ecafe8c57b07a0ea1` | [Zenodo](https://zenodo.org/records/25876748/files/Jung_2026_unified-multi-branch-exact-rational-dispatcher.pdf?download=1) |
| unified-multi-branch-exact-rational-dispatcher-reproduction-1.0.1.zip | 190,979 | `aade9c31d119f7834be85d3d638776cc65810a51c8701ccdf1bc048eba16d82e` | [Zenodo](https://zenodo.org/records/25876748/files/unified-multi-branch-exact-rational-dispatcher-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_dispatcher.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_dispatcher.py` (-ISB, -ISBO): `SUMMARY PASSED=23 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25876748](https://doi.org/10.5281/zenodo.25876748) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25417826](https://doi.org/10.5281/zenodo.25417826) |

## Cite

```bibtex
@misc{jung25417825,
  author = {Jung, Henry Chan},
  title = {A Unified Multi-Branch Exact Rational Dispatcher with Contact Guards and Semiconvergent Certificates for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876748}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
