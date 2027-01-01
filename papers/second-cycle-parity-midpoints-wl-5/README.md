# Finite-Range Certification of Second-Cycle Parity Midpoints on wL = 5, the wL = 6 Three-Phase Countdown, and an Arithmetic Zero Lattice for T = ⟨ S, e ⟩ on wR = 0

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25845276](https://doi.org/10.5281/zenodo.25845276) · [All versions: 10.5281/zenodo.25472490](https://doi.org/10.5281/zenodo.25472490) · [Zenodo record](https://zenodo.org/records/25845276)

**Keywords:** numerical semigroups, canonical ideal, colon ideal, trace ideal, Apery set, parity midpoint, zero lattice, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

We certify, within explicit finite parameter ranges on the left-only boundary w_(R) = 0 of two-sided interval perturbations ⟨x − w_(L), …, x + w_(R)⟩, three structural patterns for the enlarged numerical semigroup T_(w_(L), m, p_(L)) = ⟨e, x − w_(L), …, x⟩ = S_(w_(L), m, p_(L)) + eℕ, where S_(w_(L), m, p_(L)) = ⟨x − w_(L), …, x⟩, d = 2 + w_(L)m, x = p_(L)d + 2, a = x − w_(L), and e = x − d < a is the multiplicity of T (e ∉ S). Writing K = K(T) for the standard canonical ideal and I = (T: K) for its colon ideal (not the usual conductor [F(T) + 1, ∞)), the checked invariant is Δ(T) = |(K + I) I|, measured via the backward first difference δ_(w_(L))(m₀, j) = Δ(T_(m₀ − j)) − Δ(T_(m₀ − (j − 1))). First, on w_(L) = 5 at m₆ = 6p_(L) − 3 (p_(L) ∈ {6, …, 11}), the exit drop equals δ₅(m₆, p_(L)) = 7p_(L) + 2 and launches a second cycle of length p_(L) − 1: L₂(p_(L)) = ⌊p_(L)/2⌋ − 1 steps at σ(4, p_(L)) = 4p_(L) + 2, a single midpoint step at σ(5, p_(L)) = 6p_(L) + 2 if and only if p_(L) is odd, L₂(p_(L)) steps at σ(6, p_(L)) = 8p_(L) + 2, and a second exit δ₅(m₆, 2p_(L) − 1) = p_(L) + 2 followed by −(3p_(L) − 2). Second, on w_(L) = 6 at m₄ = 4p_(L) − 2 (p_(L) ∈ {6, …, 11}), the same three-phase template holds with exit drop 3p_(L) + 2 and two +2 recovery steps. Third, on w_(L) = 6, every point of the arithmetic progression m^((r)) = (3r + 1)p_(L) − 2r for p_(L) ∈ {6, …, 10} and r ∈ {1, 2, 3} yields a symmetric semigroup T_(m^((r))) (|PF (T_(m^((r))))| = 1), so K = T = I and Δ(T_(m^((r)))) = 0 automatically. A pure-integer, division-free script (sys only, finite sentinel inf = 10¹⁸) certifies 174/174 checks (57 + 69 + 30 + 18, including symmetry of the 15 lattice points and all six T-columns of), with its shifted control (--negative) yielding 0/174. We do not identify Δ(T) = 0 with the nearly Gorenstein property; by Herzog–Hibi–Stamate, every S in this family is already nearly Gorenstein, and Gorenstein if and only if w_(L) ∣ 2p_(L).

Open question. Is T_(m^((r))) symmetric (|PF (T_(m^((r))))| = 1, hence automatically Δ(T_(m^((r)))) = 0) along the entire lattice m^((r)) = (3r + 1)p_(L) − 2r on w_(L) = 6 for all r ≥ 4 and all p_(L) ≥ 6, and does each higher locus m^((r)) launch the same three-phase countdown with slope σ(4, p_(L))? (This question concerns T = ⟨S, e⟩, not the constant Cohen–Macaulay type δ of S.)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_second-cycle-parity-midpoints-wl-5.pdf |  | `2adb798e8cf813c099557dbd9712e3a15e576502915249d2e24db6122f89e8f9` | [Zenodo](https://zenodo.org/records/25845276/files/Jung_2026_second-cycle-parity-midpoints-wl-5.pdf?download=1) |
| second-cycle-parity-midpoints-wl-5-reproduction-1.0.2.zip |  | `b0e3a38df308385879f9481baedf0bf993ed0d494c5f971624752f00e9511ff1` | [Zenodo](https://zenodo.org/records/25845276/files/second-cycle-parity-midpoints-wl-5-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_second_cycle_zero_lattice.py` (-ISB, -ISBO): `TOTAL: 174/174 passing checks`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25845276](https://doi.org/10.5281/zenodo.25845276) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25818225](https://doi.org/10.5281/zenodo.25818225) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472491](https://doi.org/10.5281/zenodo.25472491) |

## Cite

```bibtex
@misc{jung25472490,
  author = {Jung, Henry Chan},
  title = {Finite-Range Certification of Second-Cycle Parity Midpoints on wL = 5, the wL = 6 Three-Phase Countdown, and an Arithmetic Zero Lattice for T = ⟨ S, e ⟩ on wR = 0},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25845276}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
