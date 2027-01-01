# A Damping Law That Gains Energy When Sampled, and a Midpoint Rule That Does Not

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25613027](https://doi.org/10.5281/zenodo.25613027) · [All versions: 10.5281/zenodo.25522352](https://doi.org/10.5281/zenodo.25522352) · [Zenodo record](https://zenodo.org/records/25613027)

**Keywords:** sampled-data passivity, zero-order hold, implicit midpoint rule, discrete energy balance, damping, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When a continuous-time feedback law with nonnegative damping, u(q, v) = −kq − d(v) v (k > 0, d(v) ≥ 0), is implemented on a single rotational joint of inertia I > 0 under exact zero-order hold (ZOH) of step size h > 0, does dissipation persist at the sampling instants? Starting from rest (v = 0, q ≠ 0), we prove that holding the step-start torque constant yields the exact energy increase ΔE = k³h⁴q²/(8I²) > 0, independent of the damping law d(⋅) ≥ 0 (for example, 1/16384 J at I = 1/10, k = 50, h = 1/400, q = 1). No amount of velocity damping at the step start can eliminate this positive O(h⁴) term. Beside this counterexample, we give the closed-form causal implicit midpoint torque u = −[k(q + hv/2) + dv]/[1 + kh²/(4I) + dh/(2I)], which requires no future observation and satisfies the exact discrete energy balance E(Q, V) − E(q, v) = −h d w² ≤ 0 for every step size h > 0, state (q, v) ∈ ℝ², and finite nonnegative history-dependent coefficient d ≥ 0 (with exact conservation at d = 0). Both theorems are proved analytically on their stated domains (Theorems and) and cross-checked on the tested grid by an exact rational standard-library verifier across 2,700 grid identities, 108 start-from-rest counterexamples, the 400 Hz worked case, and a 10-step history-dependent softsign damping trajectory. The results apply strictly to a single isolated joint with a fixed target, no contact, no sensor delay, no saturation, and no external force.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_damping-law-that-gains-energy-when.pdf |  | `9878700960c6f3efefa44fec6227c17acb4c143e2385e34e2fd8907355eb9c7c` | [Zenodo](https://zenodo.org/records/25613027/files/Jung_2026_damping-law-that-gains-energy-when.pdf?download=1) |
| damping-law-that-gains-energy-when-reproduction-1.0.3.zip |  | `1fd4bf53f426df3be432aa9ab73dd5aafd754bbe00a538ed4b03fcd4c2c02bcf` | [Zenodo](https://zenodo.org/records/25613027/files/damping-law-that-gains-energy-when-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_sampled_damping_midpoint.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25613027](https://doi.org/10.5281/zenodo.25613027) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25551981](https://doi.org/10.5281/zenodo.25551981) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25527003](https://doi.org/10.5281/zenodo.25527003) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25522353](https://doi.org/10.5281/zenodo.25522353) |

## Cite

```bibtex
@misc{jung25522352,
  author = {Jung, Henry Chan},
  title = {A Damping Law That Gains Energy When Sampled, and a Midpoint Rule That Does Not},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25613027}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
