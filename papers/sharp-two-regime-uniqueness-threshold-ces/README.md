# Sharp Two-Regime Uniqueness Threshold for CES Exchange Economies

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25865579](https://doi.org/10.5281/zenodo.25865579) · [All versions: 10.5281/zenodo.25822121](https://doi.org/10.5281/zenodo.25822121) · [Zenodo record](https://zenodo.org/records/25865579)

**Keywords:** CES exchange economy, equilibrium uniqueness, Hilbert elasticity, Birkhoff contraction, universal gravity, Dierker index theorem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Cao and Wang (arXiv:2612.40982v1, 2026), who proved CES pure-exchange uniqueness for σ > σ_(CW)(τ_(B), τ_(E)) = τ_(B)(τ_(E) + τ_(B))/(1 + τ_(B)²) and n-country universal gravity uniqueness for τ(K)ρ(|A|) < 1, we establish four results. (1) For any B ∈ ℝ₊₊^(H × N) (H, N ≥ 2), positive row/column diagonal scaling S, and probability vector w ∈ ℝ₊₊^(H), we prove the rectangular Birkhoff–Hilbert singular-value contraction bound σ₂(S) ≤ τ(B) (and σ₂(Ẽ) ≤ τ(E) for any E ∈ ℝ₊^(H × N) without zero rows or columns). (2) Combining this bound with an exact excess-demand quadratic identity and Dierker’s index theorem yields a two-regime uniqueness threshold σ^(*)(τ_(B), τ_(E)) across [0, 1) × [0, 1], strictly improving σ_(CW) on (0, 1) × [0, 1], recovering the Gorman and Eisenberg–Chipman proportionality cases (σ^(*)(0, τ_(E)) = σ^(*)(τ_(B), 0) = 0), and at maximal endowment heterogeneity τ_(E) = 1 giving σ^(*)(τ_(B), 1) = τ_(B)/(1 + τ_(B)) < 1/2 for all τ_(B) < 1, below the σ > 1/2 level at which Cao–Wang’s Remark 3 already applies. (3) We prove everywhere sharpness: for every (τ_(B), τ_(E)) ∈ (0, 1) × (0, 1] and every σ ∈ (0, σ^(*)(τ_(B), τ_(E))), explicit 2-consumer (Regime I) and 4-consumer (Regime II) CES economies admit at least three positive equilibria up to scale. (4) For symmetric 2-country universal gravity economies, we prove exact sharpness on the all-positive-A cone (1 + ϕ + ψ < 0, ϕ > 0, ψ < −1) versus uniqueness for every k ∈ (0, 1) on the agglomeration cone (ϕ > 0, −ϕ − 1 < ψ ≤ 0) even as τ(K)ρ(|A|) → ∞.

Open question. Theorem 2 guarantees uniqueness and local stability via Dierker’s index theorem, whereas Cao–Wang Proposition 2 also yields global geometric convergence of multiplicative tâtonnement on σ > σ_(CW); whether damped or mirror-descent tâtonnement converges globally across (σ^(*), σ_(CW)] remains open. At the exact boundary σ = σ^(*)(τ_(B), τ_(E)), whether uniqueness persists or three equilibria coalesce at a pitchfork bifurcation remains open. Theorem 4 is restricted to symmetric 2-country gravity …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-two-regime-uniqueness-threshold-ces-reproduction-1.0.3.zip | 151,061 | `1cb328f8d01e55e7051c60f49ea296e718b40041ee4400a1d0280603a7cc3fbc` | [Zenodo](https://zenodo.org/records/25865579/files/sharp-two-regime-uniqueness-threshold-ces-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_sharp-two-regime-uniqueness-threshold-ces.pdf](Jung_2026_sharp-two-regime-uniqueness-threshold-ces.pdf) | 133,566 | `5c6fa7993043ae0e8b9ebb8e6119c74c3bd5a934574e9e385d9ee31e4123622f` | [Zenodo](https://zenodo.org/records/25865579/files/Jung_2026_sharp-two-regime-uniqueness-threshold-ces.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `MANIFEST.json`, `README.md`, `SHA256SUMS`, `ces-gravity-hilbert.tex`, `verify_ces_gravity_hilbert.c`, `verify_ces_gravity_hilbert.lean`, `verify_ces_gravity_hilbert.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_ces_gravity_hilbert.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_ces_gravity_hilbert.lean`: `'AlphaPkg271.t16_universal_gravity_unbounded_cw_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_ces_gravity_hilbert.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25865579](https://doi.org/10.5281/zenodo.25865579) |
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25834052](https://doi.org/10.5281/zenodo.25834052) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25829815](https://doi.org/10.5281/zenodo.25829815) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25822122](https://doi.org/10.5281/zenodo.25822122) |

## Cite

```bibtex
@misc{jung25822121,
  author = {Jung, Henry Chan},
  title = {Sharp Two-Regime Uniqueness Threshold for CES Exchange Economies},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25865579}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
