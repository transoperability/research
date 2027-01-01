# Ancilla-Free Single-Edge Fault Detours in k-Dimensional Grids: Idle-Axis Immunity, Lockstep Optimality, and Descending-Axis Design

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25405728](https://doi.org/10.5281/zenodo.25405728) · [All versions: 10.5281/zenodo.25405727](https://doi.org/10.5281/zenodo.25405727) · [Zenodo record](https://zenodo.org/records/25405728)

**Keywords:** quantum routing, fault-tolerant swap network, k-dimensional grid, plaquette detour, lockstep optimality, exact integer arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-dimensional grid

## Abstract

Question. When a single edge fails along axis a of a center-rooted k-dimensional power-of-two grid G_(n₁ × … × n_(k)) (n_(j) = 2^(d_(j)), d_(j) ≥ 1, k ≥ 2), what is the exact minimum ancilla-free depth and swap penalty to restore exact routing? One-sentence answer. Every missing edge on an inactive line is completely free (ΔD = ΔG = 0), every active edge on an earlier axis a < k detours through an idle axis b > a at penalty ΔD = 2μ, ΔG = 4μ, and every active edge on the final axis a = k detours through a lockstep-active partner axis at optimal penalty ΔD = 3μ, ΔG = 4μ (4 layers and 6 swaps per hit on P₄, proved optimal by exhaustive search over S₄). Why it is beautiful. The swap penalty ΔG = 4μ is invariant across all axes, while the extra +1 layer per hit appears only at the final stage k when no idle axis remains—so the descending-axis ordering n₁ ≥ … ≥ n_(k) already known to minimize fault-free depth simultaneously minimizes worst-case lockstep fault latency. Exact scope. All results hold unconditionally for any k ≥ 2 and any power-of-two dimensions n_(j) = 2^(d_(j)) ≥ 2 under single-edge failure; multi-edge simultaneous faults and non-power-of-two axes remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_ancilla-free-single-edge-fault-detours.pdf](Jung_2026_ancilla-free-single-edge-fault-detours.pdf) | 102,990 | `4c4f7ed0b067b05cb129cccc4b43f9ad0a1e3815a1af777256fcb74f7df20ca1` | [Zenodo](https://zenodo.org/records/25405728/files/Jung_2026_ancilla-free-single-edge-fault-detours.pdf?download=1) |
| ancilla-free-single-edge-fault-detours-reproduction-1.0.0.zip | 108,462 | `87b444ca2a0791105d51174bdbcc548f1c4f98775c543a2f75a59e5124217b90` | [Zenodo](https://zenodo.org/records/25405728/files/ancilla-free-single-edge-fault-detours-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq7.py` (-ISB, -ISBO): `SUMMARY passed=98 failed=0 routes=95`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405728](https://doi.org/10.5281/zenodo.25405728) |

## Cite

```bibtex
@misc{jung25405727,
  author = {Jung, Henry Chan},
  title = {Ancilla-Free Single-Edge Fault Detours in k-Dimensional Grids: Idle-Axis Immunity, Lockstep Optimality, and Descending-Axis Design},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405728}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
