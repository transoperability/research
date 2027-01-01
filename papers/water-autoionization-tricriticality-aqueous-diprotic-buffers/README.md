# Water-Autoionization Tricriticality in Aqueous Diprotic Buffers: Exact Dilution Thresholds, Perfect-Square Fold Certificates, C^1 Phase-Boundary Curvature Jumps, and Sub-Classical Twin-Peak Splitting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25683270](https://doi.org/10.5281/zenodo.25683270) · [All versions: 10.5281/zenodo.25640402](https://doi.org/10.5281/zenodo.25640402) · [Zenodo record](https://zenodo.org/records/25683270)

**Keywords:** diprotic buffer capacity, water autoionization, tricritical bifurcation, saddle-node fold, perfect-square certificate, Landau expansion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the water-free diprotic buffer baseline, the acid-only buffer capacity Φ₂(h) undergoes a single pitchfork bifurcation at r:= K₁/K₂ = 16 (a:= √(r) = 4): every acid with r < 16 exhibits a unique central maximum at pH_(mid). Relaxing the K_(w) = 0 high-concentration idealization to include exact water autoionization h + K_(w)/h for a neutral-centered diprotic acid (√(K_1 K_2) = √(K_w)) collapses the total dimensionless buffer capacity to B(s; a, γ) = γ(as+4)/((s+a)^2) + s in the symmetric coordinate s = u + u⁻¹ ≥ 2 (u = h/√(K_w), γ = C/√(K_w)) and uncovers a four-phase tricritical diagram governed by four exact pure-rational theorems: (i) Midpoint Pitchfork and Universal Dilution Floor (): for 0 < a < 4, the midpoint switches from minimum to maximum across γ_c(a) = ((a+2)^2)/(4-a), which increases strictly from the infimum inf_(a > 0)γ_(c)(a) = 1, approached only in the concerted limit a → 0⁺ and never attained for a > 0 (a 16× lower infimum than a neutral monoprotic buffer’s threshold 16√(K_w)). (ii) Saddle-Node Fold and Global Perfect-Square Certificate (): for all a ≥ 3 (r ≥ 9), twin buffer peaks (present for γ > γ_(fold)(a) when a ≥ 4, and in the window γ_(fold)(a) < γ < γ_(c)(a) when 3 < a < 4) annihilate against outer water-wall minima along the rational fold curve γ_fold(a) = (27(a^2-4)^2)/(a^3) at s_fold(a) = 2a - (12)/(a), certified globally by B'(s;a,γ_fold) = ((as-2a^2+12)^2(as+7a^2-24))/(a^3(a+s)^3) ≥ 0. (iii) Exact Rational Tricritical Point and C¹ Curvature Jump (): (a, γ) = (3, 25) (r = 9) is an exact rational tricritical point where B(2 x; 3, 25) = 12 + (x^6)/(25) + O(x^8) and B'(s;3,25) = ((s-2)^2(s+13))/((s+3)^3) ≥ 0; the global peak-existence threshold γ_(th)(a) is C¹-smooth at a = 3 with common slope 35 while its second derivative jumps discontinuously by (200)/(3). (iv) Sub-Classical Water-Induced Twin-Peak Splitting (): across 3 < a < 4 (9 < r < 16), γ_c(a) - γ_fold(a) = (4(a-3)^2(a+2)^2(7a-12))/(a^3(4-a)) > 0 opens a finite concentration window γ ∈ (γ_(fold)(a), γ_(c)(a)) in which water autoionization splits a classically single-peak acid (r < 16) into two symmetric buffer peaks flanking a central minimum. All four theorems are certified by 478 pure-rational Python checks (strict fractions.Fraction arithmetic, 0-byte Dual-Mode diff). Keywords: diprotic buffer capacity, water autoionization, tricritical bifurcation, saddle-node fold, perfect-square certificate, Landau expansion, B2AGI, Transoperability, Theory of Transoperability, ToT.

Open question. (1) When pK_mid ≠ (1)/(2)pK_w, along what curve does the tricritical point (3, 25) unfold? (2) For neutral-centered triprotic acids, how many morphological phases arise and does the saddle-node fold surface admit a closed rational parameterization? (3) At what order do Debye–Hückel activity corrections shift γ_(fold)(a)? Start here. Run python3 -I -S -B -W error on verify_water_tricritical.py (plus --negative for the Phase I/II control), then test a = 7/2 across γ ∈ {45, 50, 65}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| water-autoionization-tricriticality-aqueous-diprotic-buffers-reproduction-1.0.4.zip |  | `0543450d95531c1ee8ac5a0562786ebf43446fc34c137af4bb206928853d5237` | [Zenodo](https://zenodo.org/records/25683270/files/water-autoionization-tricriticality-aqueous-diprotic-buffers-reproduction-1.0.4.zip?download=1) |
| Jung_2026_water-autoionization-tricriticality-aqueous-diprotic-buffers.pdf |  | `084ab6c52363f3bacc964f17b972e946fffbb112cfd860515730728cf245106b` | [Zenodo](https://zenodo.org/records/25683270/files/Jung_2026_water-autoionization-tricriticality-aqueous-diprotic-buffers.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `expected.txt`, `main.tex`, `manifest.json`, `verify_water_tricritical.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_water_tricritical.py` (-ISB, -ISBO): `ALL GATES PASSED: 4/4 (pure-rational exact arithmetic)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25683270](https://doi.org/10.5281/zenodo.25683270) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25677716](https://doi.org/10.5281/zenodo.25677716) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25646001](https://doi.org/10.5281/zenodo.25646001) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25644859](https://doi.org/10.5281/zenodo.25644859) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25640403](https://doi.org/10.5281/zenodo.25640403) |

## Cite

```bibtex
@misc{jung25640402,
  author = {Jung, Henry Chan},
  title = {Water-Autoionization Tricriticality in Aqueous Diprotic Buffers: Exact Dilution Thresholds, Perfect-Square Fold Certificates, C^1 Phase-Boundary Curvature Jumps, and Sub-Classical Twin-Peak Splitting},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25683270}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
