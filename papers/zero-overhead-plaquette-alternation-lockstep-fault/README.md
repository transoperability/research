# Zero-Overhead Plaquette Alternation for Lockstep Fault Detours in k-Dimensional Grids: Minimax Fatigue and Axis-Crosstalk Parity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25405191](https://doi.org/10.5281/zenodo.25405191) · [All versions: 10.5281/zenodo.25405190](https://doi.org/10.5281/zenodo.25405190) · [Zenodo record](https://zenodo.org/records/25405191)

**Keywords:** quantum routing, fault-tolerant swap network, k-dimensional grid, plaquette alternation, edge fatigue, crosstalk mitigation, exact integer arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-dimensional grid

## Abstract

Question. During the final lockstep stage (a = k) of a center-rooted k-dimensional power-of-two grid G_(n₁ × … × n_(k)) (n_(j) = 2^(d_(j)), d_(j) ≥ 1, k ≥ 2), can alternating a single-edge fault detour across distinct partner plaquettes reduce peak edge fatigue and consecutive-hit crosstalk without increasing the optimal (ΔD, ΔG) = (3μ_(k), 4μ_(k)) penalty? One-sentence answer. Yes: all P(v) = ∑_b=1^k-1 c(v_b, n_b) valid partner plaquettes around the failed edge e^(*) = {A, B} are strictly edge-disjoint, so round-robin alternation over any r ∈ {1, …, P(v)} of them preserves (ΔD, ΔG) = (3μ_(k), 4μ_(k)) identically, cuts peak bridge-edge load from 2μ_(k) to 2⌈μ_(k)/r⌉ and peak parallel-edge load from 2μ_(k) to μ_(k) + ⌈μ_(k)/r⌉, and eliminates consecutive same-plaquette repeats for all r ≥ 2. Why it is beautiful. Plaquette switching is completely free in both depth and gate count because non-selected active lines execute their native swap in parallel inside the same 4-layer window—yet eliminating consecutive same-axis repeats obeys a sharp wrap-around parity law: an interleaved pool of r plaquettes over A axes incurs zero same-axis repeats when A ∣ r or μ_(k) ≤ r, and exactly ⌊(μ_(k) − 1)/r⌋ wrap-around repeats when r ≡ 1 (mod A) (r > A, μ_(k) > r). Exact scope. All results hold unconditionally for any k ≥ 2, any power-of-two dimensions n_(j) = 2^(d_(j)) ≥ 2, and any single failed edge e^(*) on the final stage a = k; multi-edge simultaneous faults and non-uniform physical error weights remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_zero-overhead-plaquette-alternation-lockstep-fault.pdf |  | `5adf6747c7cfbd8b214fe29e1ac628bb9b57012cebc197be464c35f23ab529be` | [Zenodo](https://zenodo.org/records/25405191/files/Jung_2026_zero-overhead-plaquette-alternation-lockstep-fault.pdf?download=1) |
| zero-overhead-plaquette-alternation-lockstep-fault-reproduction-1.0.0.zip |  | `04fb4b25ccec62b7bb340afde3b3a5b949b0e5d490ac05bd87a7badcc0fdc26f` | [Zenodo](https://zenodo.org/records/25405191/files/zero-overhead-plaquette-alternation-lockstep-fault-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq8.py` (-ISB, -ISBO): `TBL nk=32 mu=7 r=4 dD=21 dG=28 bmax=4 pmax=9 consec=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405191](https://doi.org/10.5281/zenodo.25405191) |

## Cite

```bibtex
@misc{jung25405190,
  author = {Jung, Henry Chan},
  title = {Zero-Overhead Plaquette Alternation for Lockstep Fault Detours in k-Dimensional Grids: Minimax Fatigue and Axis-Crosstalk Parity},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405191}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
