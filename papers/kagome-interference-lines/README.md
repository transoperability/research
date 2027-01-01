# Order-by-Interference Breakdown, Lower Variational Energy, and Extensive Saturation-Line Degeneracy on the Kagome Lattice

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25610466](https://doi.org/10.5281/zenodo.25610466) · [All versions: 10.5281/zenodo.25579682](https://doi.org/10.5281/zenodo.25579682) · [Zenodo record](https://zenodo.org/records/25610466)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, order-by-interference breakdown, lower variational energy, extensive saturation-line degeneracy

## Abstract

Shen, Zhang, Lou, and Pan (arXiv:2612.25734v1) introduced three order-by-interference (OBI) conditions—(i) local frustration-freeness, (ii) exact partially disordered (PD) ground states, and (iii) no extraneous ground states—and established them on the triangular lattice at Γ = 3J_(⟂) (Eq. (7)). In their Discussion (p. 5), they ask whether the kagome analog at Γ = 2J_(⟂) (with candidate energy E = −NΓ²/(18J_(⟂))) is frustration free and whether its ground state is unique, explicitly qualifying this “provided no other process affects the flips and exchanges.” We answer this proviso directly for the projected first-order kagome Hamiltonian H₁. First, direct A–B spin exchange acts as precisely that additional process and breaks condition (i) for every Γ, leaking out of the PD manifold with exact variance Var_(H₁)(Φ_(PD)) = N/24 at Γ = 2J_(⟂) (in units J_(⟂) = 1), verified explicitly on the 2 × 2 (N = 12, variance 1/2) and 3 × 3 (N = 27, variance 9/8) periodic clusters. Second, on the 2 × 2 periodic kagome cluster, a six-arrangement local block of 2h_(t) has spectrum {−1, −1, +1, +1, +1, +5} (h_(t) has {−1/2, −1/2, +1/2, +1/2, +1/2, +5/2}) and yields an exact variational witness with Rayleigh quotient below −413/100 < −4 = −(N/3)J_(⟂) (shifted power iteration reaches −4.284619, or −0.357 per site). Third, along the kagome saturation line μ⁽²⁾ = J_(⟂) − Γ²/(4J_(⟂)) (k = 2 case of μ^(k) = (k)/(2)J_⊥ - (^2)/(2kJ_⊥), E_0^(k) = -(N^2)/(6kJ_⊥)), H₁ − E₀ is a sum of rank-one positive semidefinite triangle terms on the constrained manifold of configurations with no two adjacent down spins. On 2 × 2 this manifold has dimension 108, exact rank 99, and nullity 9, spanned by the 9 weighted product eigenstates indexed by honeycomb dimer coverings (the classical kagome 1/3-plateau states); on 3 × 3 all 42 such weighted dimer-covering states are exact eigenstates at E₀. Hence condition (iii) fails on every periodic cluster (L_(x), L_(y) ≥ 2), with ground-state degeneracy bounded below by the honeycomb dimer-covering count (whether the full kernel equals that span beyond 2 × 2 is left open).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_kagome-interference-lines.pdf](Jung_2026_kagome-interference-lines.pdf) | 95,053 | `8d605058b19c012ea6c0c226360bd05e9b7b236f9fab9b090e05a0e09570ef4d` | [Zenodo](https://zenodo.org/records/25610466/files/Jung_2026_kagome-interference-lines.pdf?download=1) |
| kagome-interference-lines-reproduction-1.0.1.zip | 133,925 | `400622457ce09f2ca0815554dfb98b9c6eb27bc9147d5085132f1caf9b972c8d` | [Zenodo](https://zenodo.org/records/25610466/files/kagome-interference-lines-reproduction-1.0.1.zip?download=1) |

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
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25610466](https://doi.org/10.5281/zenodo.25610466) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579683](https://doi.org/10.5281/zenodo.25579683) |

## Cite

```bibtex
@misc{jung25579682,
  author = {Jung, Henry Chan},
  title = {Order-by-Interference Breakdown, Lower Variational Energy, and Extensive Saturation-Line Degeneracy on the Kagome Lattice},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25610466}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
