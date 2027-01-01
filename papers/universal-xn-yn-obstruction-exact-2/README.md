# Universal Xn/Yn Obstruction, Exact 2-Adic Kernel Dimension, and Diagonal-Y R*=1 Recovery in Rotated Dehn-Twisted Toric Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25395592](https://doi.org/10.5281/zenodo.25395592) · [All versions: 10.5281/zenodo.25395591](https://doi.org/10.5281/zenodo.25395591) · [Zenodo record](https://zenodo.org/records/25395592)

**Keywords:** rotated toric codes, Dehn twist, encoded fusion, GF(2) symplectic geometry, B2AGI, Transoperability, Theory of Transoperability, ToT, $\mathbbF_2$ symplectic geometry

## Abstract

On unrotated Dehn-twisted toric codes TC(d₁, d₂; s) (2d₁d₂ edge qubits), every coprime twist gcd (d₂, s) = 1 restores one-round (R^(*) = 1) encoded fusion on the pure CSS basis q_(CSS), and uniform Y^(n) succeeds whenever gcd (d₂, d₁ − s) = gcd (d₂, d₁ + s) = 1. Here we drop the unrotated edge-lattice assumption and analyze rotated Dehn-twisted toric codes RTC(d₁, d₂; s) on n = d₁d₂ vertex qubits (d₁ ≥ 2, 2 ∣ d₂, 0 ≤ s < d₂, 2 ∣ (d₁ + s)). First, we prove that both pure-CSS X^(n) (and Z^(n)) and uniform Y^(n) universally fail R^(*) = 1 on RTC(d₁, d₂; s): _F_2(S ∩ F_X^n) = (d_1 d_2)/(2) - 1 ≥ 1, while dim_(𝔽₂)(S ∩ F_(Y^(n))) = d₁ + gcd (d₂, s) − 2 − 1[v₂(s) ≥ v₂(d₂)] ≥ 1 (with X^(n), Y^(n) ∈ S ⇔ 2 ∣ d₁). Second, we prove for all (d₁, d₂; s) that the diagonal-Y basis q_(diag) (Y on r + c even, X on r + c odd) satisfies L(q_(diag)) ∈ N and achieves R^(*) = 1 if and only if gcd (d₂, d₁ − s) = 2. Third, we show that {q_(diag), q_(diag)⁽⁰⁾} (flipping X ↔ Y on row r = 0) universally achieves R^(*) = 1 across all 150 lattices with 2 ≤ d₁ ≤ 11 and d₂ ≤ 10, identify a d₂ = 12 counterexample at (6, 12; 0), and certify universal R^(*) = 1 recovery across all 231 lattices (2 ≤ d₁, d₂ ≤ 12) via a six-member {X, Y}-atlas using a zero-dependency pure-integer Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-xn-yn-obstruction-exact-2-reproduction-1.0.0.zip | 100,947 | `dd53efce09a8f93f19961b70abda7a5114284941d40f3d077cd15e8396b9b41c` | [Zenodo](https://zenodo.org/records/25395592/files/universal-xn-yn-obstruction-exact-2-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_universal-xn-yn-obstruction-exact-2.pdf](Jung_2026_universal-xn-yn-obstruction-exact-2.pdf) | 94,266 | `c239bb0d92204c9b1bc2e117faca06568f11dfb8ea19302551615830d423d33c` | [Zenodo](https://zenodo.org/records/25395592/files/Jung_2026_universal-xn-yn-obstruction-exact-2.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ROTATED_TWISTED_TORIC_PASS lattices=231 comm=231/231 x_css=231/231 uniform_y=231/231 diag_iff=231/231 d10_2basis=150/150`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25395592](https://doi.org/10.5281/zenodo.25395592) |

## Cite

```bibtex
@misc{jung25395591,
  author = {Jung, Henry Chan},
  title = {Universal Xn/Yn Obstruction, Exact 2-Adic Kernel Dimension, and Diagonal-Y R*=1 Recovery in Rotated Dehn-Twisted Toric Codes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25395592}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
