# Sharp Rényi Interpolation, Petz Affinity Sharpening, and Two-Qubit Spectral Width for Purified Gibbs States

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-02 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25873039](https://doi.org/10.5281/zenodo.25873039) · [All versions: 10.5281/zenodo.25857447](https://doi.org/10.5281/zenodo.25857447) · [Zenodo record](https://zenodo.org/records/25873039)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, \\ purified Gibbs state, R\'enyi entropy, area law, Petz affinity, spectral width

## Abstract

Shiu and Huang (arXiv:2612.48681v1) proved that for purified Gibbs states |Ψ_(β)⟩ across a bipartition L ∣ R, a strength-controlled Rényi area law holds on arbitrary interaction graphs if and only if α ≥ 1/2. Here we establish five exact algebraic refinements, verified by a pure-integer rational checker. First, under max_(i)p_(i) ≥ q = x² with 1/R ≤ x < 1, we construct a sharp interpolation functional Φ_(α)(R, q) bridging α = 1/2 and α = ∞ that strictly improves on both endpoint bounds for x > 1/R and attains equality on an (M + 1)-atom family (). Second, we derive the closed-form high-temperature linear slope s_(α) < c₁ of Φ_(α) for every α > 1/2, α ≠ 1, contrasting with the O(β^(2α)) entropy scaling for α ∈ (1/2, 1) (). Third, using Petz’s unrelaxed minimum relative entropy B_(β), we prove exact polynomial inequalities comparing B_(β), the spectral-width bound, and the separation cost C_(β) for two-qubit Ising and negative-sign swap couplings (). Fourth, Golden–Thompson and Hoeffding’s lemma yield S_(∞)(Ψ_(β)) ≤ D(ρ₀∥ρ_(β)) ≤ β²Δ²/8, beating βΔ/2 iff 0 < βΔ < 4 (). Fifth, we determine the exact local-shift spectral width Δ_(λ) = 2(|J_(x)|+|J_(y)|+|J_(z)|−min_(i)|J_(i)|) for two-qubit XYZ couplings ().

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_renyi-gibbs-area.pdf](Jung_2026_renyi-gibbs-area.pdf) | 116,151 | `3f1d1d72c10d1a60ae4651c37914eef10bdd9820004422d22e3971e4a28b960c` | [Zenodo](https://zenodo.org/records/25873039/files/Jung_2026_renyi-gibbs-area.pdf?download=1) |
| renyi-gibbs-area-reproduction-1.0.3.zip | 132,266 | `b9af9d257a377a5291b861649339a7620836d02ca614663a15bdf182a0c534d8` | [Zenodo](https://zenodo.org/records/25873039/files/renyi-gibbs-area-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verify_renyi_area_law.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_renyi_area_law.py` (-ISB, -ISBO): `ALL_5_CHECKS_PASS RENYI_GIBBS_AREA_2612_48681`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-02 | [10.5281/zenodo.25873039](https://doi.org/10.5281/zenodo.25873039) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25860789](https://doi.org/10.5281/zenodo.25860789) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25857448](https://doi.org/10.5281/zenodo.25857448) |

## Cite

```bibtex
@misc{jung25857447,
  author = {Jung, Henry Chan},
  title = {Sharp Rényi Interpolation, Petz Affinity Sharpening, and Two-Qubit Spectral Width for Purified Gibbs States},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25873039}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
