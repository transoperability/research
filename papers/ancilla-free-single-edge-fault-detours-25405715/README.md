# Ancilla-Free Single-Edge Fault Detours on the Center Row of 2D Grids with Exact Logarithmic Penalty

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25405716](https://doi.org/10.5281/zenodo.25405716) · [All versions: 10.5281/zenodo.25405715](https://doi.org/10.5281/zenodo.25405715) · [Zenodo record](https://zenodo.org/records/25405716)

**Keywords:** quantum Fourier transform, Move\_m transversal, 2D grid routing, fault-tolerant detour, missing edge, plaquette conjugation, midpoint asymmetry, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal

## Abstract

Real planar quantum processors suffer defective nearest-neighbor couplers. We consider the center-rooted two-stage Move_(rc) circuit on the 2D grid G_(r × c) (r = 2^(d₁) ≥ 2, c = 2^(d₂) ≥ 2, m = rc, source s = (s_(x), s_(y)) = (r/2, c/2)) when a single horizontal edge e^(*) = {(u, s_(y)), (u + 1, s_(y))} (0 ≤ u ≤ r − 2) along the center row y = s_(y) is removed. Using the intact 4-cycle plaquette connecting e^(*) to the adjacent row y = s_(y) − 1 (which always exists since s_(y) ≥ 1), we replace each swap or CSWAP across e^(*) with a zero-ancilla three-step conjugation detour: two parallel vertical swaps pre, the intact horizontal swap or CSWAP on row s_(y) − 1, and two parallel vertical swaps post. This preserves exact routing for every target (j_(x), j_(y)), restores every vertex on row s_(y) − 1 identically before Stage 2, never touches e^(*), leaves Stage 2 completely intact, and incurs zero CSWAP penalty and zero controlled-depth penalty (exact m − 1 CSWAPs and d₁ + d₂ controlled depth). Each traversal of e^(*) adds exactly +2 uncontrolled layers and +4 uncontrolled grid-edge swaps, yielding total penalties ΔD(e^(*)) = 2μ(r, u) and ΔG(e^(*)) = 4μ(r, u), where μ(r, u) is the edge multiplicity in the centered 1D Stage-1 circuit. We prove three exact multiplicity laws: (i) the central split edge u = r/2 − 1 has minimum multiplicity μ = 1 for all d₁ ≥ 1 (ΔD = 2, ΔG = 4); (ii) the left neighbor u = r/2 − 2 achieves the strict unique maximum μ_(max) = 2d₁ − 3 for all d₁ ≥ 3 (ΔD_(max) = 4log₂r − 6, ΔG_(max) = 8log₂r − 12); and (iii) floor-midpoint rounding creates an exact left/right asymmetry, with the right neighbor u = r/2 having multiplicity μ = 2d₁ − 4 for all d₁ ≥ 3 (saving 2 layers and 4 swaps relative to the left neighbor). Pure integer Python verification (sys only; zero floats, divisions, or asserts) confirms all formulas and 408/408 faulty-edge detour routes across 4 grids and every center-row edge (53/53 checks, dual-mode zero diff, negative control exit status 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_ancilla-free-single-edge-fault-detours.pdf](Jung_2026_ancilla-free-single-edge-fault-detours.pdf) | 116,819 | `42d82cf8680a60446f828d5ff9f8c8013bbab6d9664afa07494d496d8e1148f2` | [Zenodo](https://zenodo.org/records/25405716/files/Jung_2026_ancilla-free-single-edge-fault-detours.pdf?download=1) |
| ancilla-free-single-edge-fault-detours-reproduction-1.0.0.zip | 126,679 | `bebbfd17a1b21c534a0a9f14713bee87e139c8f61608280ac9fb22a5351f6d09` | [Zenodo](https://zenodo.org/records/25405716/files/ancilla-free-single-edge-fault-detours-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq6.py` (-ISB, -ISBO): `SUMMARY passed=53 failed=0 routes=408`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405716](https://doi.org/10.5281/zenodo.25405716) |

## Cite

```bibtex
@misc{jung25405715,
  author = {Jung, Henry Chan},
  title = {Ancilla-Free Single-Edge Fault Detours on the Center Row of 2D Grids with Exact Logarithmic Penalty},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405716}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
