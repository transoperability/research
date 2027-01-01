# Local-curvature adaptive weights and reverse-halving restarts remove the need for a known optimal value

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-02 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25875971](https://doi.org/10.5281/zenodo.25875971) · [All versions: 10.5281/zenodo.25828236](https://doi.org/10.5281/zenodo.25828236) · [Zenodo record](https://zenodo.org/records/25875971)

**Keywords:** Gauss-Newton methods, adaptive optimization, reverse-halving restart, generalized smoothness, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Yudin and Gasnikov, we prove three statements for accelerated Gauss–Newton methods. (1) With weights defined by A_(k) = A_(k − 1) + α_(k), H_(k)α_(k)² = A_(k), and a_(k) ≔ α_(k)/A_(k) (so A_(k)H_(k)a_(k)² = 1) set by the accepted local curvature H_(k) > 0, a minorizing model gives Δ(x_K)≤ 2R^2/(∑_k=1^K H_k^-1/2)^2 in the exact case (e_(k) = 0), and Δ(x_K)≤ 2R^2/(∑_k=1^K H_k^-1/2)^2 + KE under additive acceptance slack 0 ≤ e_(k) ≤ Ē. (2) Under sharpness Δ(x) ≥ κ dist(x, X_(*)) and an acceptance oracle supplying H_(k) ≤ H̄ (same model), a reverse-halving restart schedule needs no knowledge of f_(*) or κ and reaches Δ ≤ κ²/(32H̄) within max5,162HΔ_0/ iterations; if the subproblems are solved as stated and each acceptance test is relaxed by an additive slack at most Ē ≤ κ²/(192H̄), it reaches Δ ≤ 5κ²/(384H̄) < κ²/(64H̄) within max1,32√(c_0) iterations, with c₀ ≔ H̄Δ₀/κ². (3) Among real-length geometric schedules with base b > 1, the worst-case bound B(b)=max/(b-1), √(2c_0) b^4/(b-1)^2 is uniquely minimized at b = 2 if and only if c₀ ≥ 1/128; for 0 < c₀ < 1/128 the unique minimizer is the root b > 2 of b-1=√(2c_0) b^3.

Open question. Extending Theorem 2(b) to stochastic or sketched oracles with unknown noise variance, or to inexact linearizations inside the subproblem, replacing the deterministic acceptance-slack bound by a high-probability bound across restarts; quantifying the exact constant shift from integer rounding of epoch lengths near b = 2. Start here. Run python3 -I -B verify_lc_rh_agn.py and test additive sub-Gaussian noise at fixed c_(start)/c_(end) ratio.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| local-curvature-adaptive-weights-reverse-halving-reproduction-1.0.4.zip | 126,929 | `c140a3977719ed986ab6058251114a1478b6ee8b58f9dbead67fb130e64d40a5` | [Zenodo](https://zenodo.org/records/25875971/files/local-curvature-adaptive-weights-reverse-halving-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_local-curvature-adaptive-weights-reverse-halving.pdf](Jung_2026_local-curvature-adaptive-weights-reverse-halving.pdf) | 104,943 | `9321035011420fc36e3ddafd57b4728f411bd72bae1078883d91ffc7a3303b81` | [Zenodo](https://zenodo.org/records/25875971/files/Jung_2026_local-curvature-adaptive-weights-reverse-halving.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_lc_rh_agn.c`, `verify_lc_rh_agn.lean`, `verify_lc_rh_agn.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_lc_rh_agn.c` (-O0, -O3): `ALL_PASS_LC_RH_AGN`
- `verify_lc_rh_agn.lean`: `'LocalCurvatureRestartAgn.master_packaging_lc_rh_agn' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_lc_rh_agn.py` (-ISB, -ISBO): `ALL_PASS_LC_RH_AGN`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-02 | [10.5281/zenodo.25875971](https://doi.org/10.5281/zenodo.25875971) |
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25868318](https://doi.org/10.5281/zenodo.25868318) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25857862](https://doi.org/10.5281/zenodo.25857862) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25848884](https://doi.org/10.5281/zenodo.25848884) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828237](https://doi.org/10.5281/zenodo.25828237) |

## Cite

```bibtex
@misc{jung25828236,
  author = {Jung, Henry Chan},
  title = {Local-curvature adaptive weights and reverse-halving restarts remove the need for a known optimal value},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25875971}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
