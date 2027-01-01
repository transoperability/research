# Cue Combination Under Correlation and the Decay of Recursive Binary Channels

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25545011](https://doi.org/10.5281/zenodo.25545011) · [All versions: 10.5281/zenodo.25522479](https://doi.org/10.5281/zenodo.25522479) · [Zenodo record](https://zenodo.org/records/25545011)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, cue combination under correlation, decay, recursive binary channels

## Abstract

We compute the exact quadratic optimality gap of inverse-variance cue combination under independent noise, record the covariance boundary where combining two cues yields zero variance reduction, and derive the exact correlation and accuracy decay along a finite cascade of binary symmetric channels. Under independent scalar cues with variances a, b > 0, shifting the optimal weight w^(*) = b/(a + b) by any perturbation δ increases variance by exactly δ²(a + b). When the cues share covariance c, we invoke the general clipped-combination theorem proved in our companion paper (Averaging Two Estimators Under Correlated Errors, 2026) rather than re-proving it: strict variance reduction over both cues holds if and only if c < min (a, b), and vanishes whenever c ≥ min (a, b) (including equal variances with perfect correlation, a = b = c, as one boundary point). For a Markov chain of k ≥ 0 independent binary symmetric channels BSC(ε) with ε ∈ [0, 1/2] and η = 1 − 2ε, we prove by matrix induction that the end-to-end correlation is η^(k) and the uniform-input accuracy is (1 + η^(k))/2; at ε = 1/8 (η = 3/4), correlation crosses below 1/3 at k = 4 (η⁴ = 81/256, accuracy 337/512) and drops to 243/1024 at k = 5 (accuracy 1267/2048), while ε = 1/2 collapses information immediately for all k ≥ 1. A standard-library exact rational script verifies 100 optimality-gap instances, 45 correlated-cue consistency checks, and exact matrix powers for k = 0, …, 6 and the ε = 1/2 collapse boundary.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| cue-combination-under-correlation-decay-recursive-reproduction-1.0.1.zip |  | `a659d2dc6ecc85b6e5034363041c2c19d024007215841da1c89882b218371051` | [Zenodo](https://zenodo.org/records/25545011/files/cue-combination-under-correlation-decay-recursive-reproduction-1.0.1.zip?download=1) |
| Jung_2026_cue-combination-under-correlation-decay-recursive.pdf |  | `06a12f29607148442647ed5ae24fdb3751ae7e6d70caa365f61bc61d76b43a4d` | [Zenodo](https://zenodo.org/records/25545011/files/Jung_2026_cue-combination-under-correlation-decay-recursive.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_cue_bsc.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_cue_bsc.py` (-ISB, -ISBO): `BSC_collapse_eps=1/2 PASS k=1..5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25545011](https://doi.org/10.5281/zenodo.25545011) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25522480](https://doi.org/10.5281/zenodo.25522480) |

## Cite

```bibtex
@misc{jung25522479,
  author = {Jung, Henry Chan},
  title = {Cue Combination Under Correlation and the Decay of Recursive Binary Channels},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25545011}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
