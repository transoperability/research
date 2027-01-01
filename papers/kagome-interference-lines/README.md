# Order-by-Interference Breakdown, Lower Variational Energy, and Extensive Saturation-Line Degeneracy on the Kagome Lattice

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-29 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25732110](https://doi.org/10.5281/zenodo.25732110) · [All versions: 10.5281/zenodo.25579682](https://doi.org/10.5281/zenodo.25579682) · [Zenodo record](https://zenodo.org/records/25732110)

**Keywords:** kagome lattice, order by interference, frustrated magnetism, variational energy, saturation line, dimer coverings, B2AGI, Transoperability, Theory of Transoperability, ToT, \kwstring

## Abstract

Shen, Zhang, Lou, and Pan (arXiv:2612.25734v1) introduced three order-by-interference (OBI) conditions—(i) local frustration-freeness, (ii) exact partially disordered (PD) ground states, and (iii) no extraneous ground states—and established them on the triangular lattice at the zero-field point Γ = 3J_(⟂) (with energy −NJ_(⟂)/2) and along a threefold saturation-edge line μ = (3)/(2)J_⊥ - ^2/(6J_⊥) with energy −NΓ²/(18J_(⟂)) (Eq. (7)). In their Discussion, they note that a kagome state with a free sublattice has k = 2 and place the candidate point at Γ = 2J_(⟂), explicitly qualifying this “provided no other process affects the flips and exchanges” (without stating a kagome energy formula; for k = 2, the free-sublattice energy is −NΓ/6 = −(N/3)J_(⟂) at Γ = 2J_(⟂), matching E₀⁽²⁾ = −NΓ²/(12J_(⟂)), whereas the denominator 18 belongs strictly to the triangular k = 3 saturation line). We answer this proviso directly for the projected first-order kagome Hamiltonian H₁. First, direct A–B spin exchange acts as precisely that additional process and breaks condition (i) for every Γ, leaking out of the PD manifold with exact variance Var_(H₁)(Φ_(PD)) = N/24 at Γ = 2J_(⟂) (in units J_(⟂) = 1), verified explicitly on the 2 × 2 (N = 12, variance 1/2) and 3 × 3 (N = 27, variance 9/8) periodic clusters. Second, on the 2 × 2 periodic kagome cluster, a six-arrangement local block of 2h_(t) has spectrum {−1, −1, +1, +1, +1, +5} and yields an exact variational witness with Rayleigh quotient strictly below −413/100 < −4 = −(N/3)J_(⟂) (independent shifted power iteration reaches −4.284619, or −0.357 per site). Third, along the kagome saturation line μ⁽²⁾ = J_(⟂) − Γ²/(4J_(⟂)) with E₀⁽²⁾ = −NΓ²/(12J_(⟂)), H₁ − E₀ is a sum of rank-one positive semidefinite triangle terms on the constrained manifold of configurations with no two adjacent down spins. For Γ ≠ 0, the weighted product eigenstates Ψ_(D) indexed by honeycomb dimer coverings are linearly independent at E₀; on 2 × 2 this manifold has dimension 108, exact rank 99, and nullity 9 spanned by the 9 states Ψ_(D), and on 3 × 3 all 42 states Ψ_(D) are exact eigenstates at E₀. Hence the kagome saturation-line analog of condition (iii) fails on every periodic cluster (L_(x), L_(y) ≥ 2, Γ ≠ 0), with degeneracy bounded below by the honeycomb dimer-covering count (extensive by the mapping to the classical 1/3-plateau manifold of Damle and Senthil). A companion pure-Init Lean 4 file is included for reference only and was not recompiled in this build environment.

Open question. (1) Whether the full ground-state kernel on the saturation line equals the span of the honeycomb dimer coverings on periodic clusters larger than 2 × 2 is not checked here. (2) Whether E₀ < −(N/3)J_(⟂) extends to a uniform energy-density gap below −J_(⟂)/3 per site in the thermodynamic limit remains open. Start here. Verify the exact 2 × 2 and 3 × 3 calculations via verification/verify_kagome_interference_lines.py and verification/replay_kagome_interference.c. Our literature search covered arXiv (OpenAlex was rate-limited and not included in this sweep).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_kagome-interference-lines.pdf |  | `abc06be9b4b426ed301b73574a7f1ddab964fd7c0992e9d39e98ce0d2d3f537f` | [Zenodo](https://zenodo.org/records/25732110/files/Jung_2026_kagome-interference-lines.pdf?download=1) |
| kagome-interference-lines-reproduction-1.0.2.zip |  | `96d218231ea21b8ec6daee5160a0bddef20aa70fc7b18ab801a4bc218d54373d` | [Zenodo](https://zenodo.org/records/25732110/files/kagome-interference-lines-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `KagomeInterferenceLines.lean`: `'KagomeInterferenceLines.thm5_kagome_2x2_hard_hexagon_108_and_9_max_indep_sets' depends on axioms: [propext]`
- `replay_kagome_interference.c` (-O0, -O3): `OVERALL=PASS`
- `check_independent_kagome_interference_lines.py` (-ISB, -ISBO): `ALL_OK`
- `verify_kagome_interference_lines.py` (-ISB, -ISBO): `OVERALL_STATUS: PASS`
- `verify_kagome_interference_lines_second.py` (-ISB, -ISBO): `VERDICT=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25732110](https://doi.org/10.5281/zenodo.25732110) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25610466](https://doi.org/10.5281/zenodo.25610466) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579683](https://doi.org/10.5281/zenodo.25579683) |

## Cite

```bibtex
@misc{jung25579682,
  author = {Jung, Henry Chan},
  title = {Order-by-Interference Breakdown, Lower Variational Energy, and Extensive Saturation-Line Degeneracy on the Kagome Lattice},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25732110}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
