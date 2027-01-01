# Ancilla-Free Single-Edge Fault Detours in k-Dimensional Grids: Idle-Axis Immunity, Lockstep Optimality, and Descending-Axis Design

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25873740](https://doi.org/10.5281/zenodo.25873740) · [All versions: 10.5281/zenodo.25405727](https://doi.org/10.5281/zenodo.25405727) · [Zenodo record](https://zenodo.org/records/25873740)

**Keywords:** quantum routing, fault-tolerant swap network, k-dimensional grid, plaquette detour, lockstep optimality, exact integer arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-dimensional grid

## Abstract

For the fixed center-rooted adjacent-swap schedule on a k-dimensional power-of-two grid G_(n₁ × … × n_(k)) (n_(j) = 2^(d_(j)), d_(j) ≥ 1, k ≥ 2), when a single edge fails along axis a, what ancilla-free depth and swap penalty restore exact routing, and is the final-axis detour optimal among words on the plaquette path P₄? We classify all three exhaustive cases in terms of the Stage-a edge multiplicity μ: inactive lines (a < k) incur ΔD = ΔG = 0; active lines on earlier axes (a < k) detour through an idle partner axis b > a at penalty ΔD = 2μ, ΔG = 4μ; and active lines on the final axis (a = k) detour through a lockstep-active partner axis at penalty ΔD = 3μ, ΔG = 4μ (4 layers and 6 swaps per hit; optimal among swap words confined to P₄ by exhaustive search over S₄—global optimality over the full grid is open). Independent breadth-first search on the 2 × 3 grid matches both constructions. Ordering axes descending minimizes the worst-case layer penalty across all axes.

Open question. Global grid optimality. Prove that the Case 2 (2μ, 4μ) and Case 3 (3μ, 4μ) constructions are depth- and swap-optimal over arbitrary detours and schedule rearrangements in general kD grids, or exhibit a strictly cheaper detour beyond the 2 × 3 case.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_ancilla-free-single-edge-fault-detours.pdf](Jung_2026_ancilla-free-single-edge-fault-detours.pdf) | 113,741 | `48f77255eeaf843bcc5699fd13ea0f221b1f6848a52b15ecb720ed94eb3d2b32` | [Zenodo](https://zenodo.org/records/25873740/files/Jung_2026_ancilla-free-single-edge-fault-detours.pdf?download=1) |
| ancilla-free-single-edge-fault-detours-reproduction-1.0.1.zip | 123,644 | `c951229852cdfbca1f43117c09942be24855fb33c22dfbce854e2dc7450879c4` | [Zenodo](https://zenodo.org/records/25873740/files/ancilla-free-single-edge-fault-detours-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq7.py` (-ISB, -ISBO): `SUMMARY passed=7 failed=0 formula_checks=20`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25873740](https://doi.org/10.5281/zenodo.25873740) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405728](https://doi.org/10.5281/zenodo.25405728) |

## Cite

```bibtex
@misc{jung25405727,
  author = {Jung, Henry Chan},
  title = {Ancilla-Free Single-Edge Fault Detours in k-Dimensional Grids: Idle-Axis Immunity, Lockstep Optimality, and Descending-Axis Design},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25873740}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
