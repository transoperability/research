# Logarithmic-Over-Linear Dispersion Gap and Improved Rate Bounds on the Unit Square

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2027-01-02 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25875715](https://doi.org/10.5281/zenodo.25875715) · [All versions: 10.5281/zenodo.25840649](https://doi.org/10.5281/zenodo.25840649) · [Zenodo record](https://zenodo.org/records/25875715)

**Keywords:** dispersion constant, unit square, golden-ratio lattice, Fibonacci blocks, empty axis-parallel rectangles, discrepancy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Huang (arXiv:2612.48008v1) resolves the Kritzinger–Wiart conjecture by proving that the asymptotic dispersion constant of the unit square is γ:= ^3/√(5) = 1 + 2/√(5), with γ/(N + 1) ≤ γ − Ndisp (N) ≤ 14/log N (N ≥ 2), and asks for the exact order of γ − Ndisp (N). We sharpen both sides. First, a zero-endcap golden-ratio rectangle bridge transfers exact one-dimensional Kronecker deficits directly to dispersion, giving disp(N) ≤ γ/(N + 1 + 1/(4√(5))) for all N ≥ 1 and an odd-Fibonacci-block family proving limsup_N→∞(N)/(log N)(γ - Ndisp(N)) ≥ γ/(12log) ≈ 0.328065, disproving O(1/N). Second, a dominating tail kernel gives the exact supremum J_(max) ≈ 0.106391 (6.515× sharper than log 2), and combining it with nonempty-strip improvements inside Huang’s core integral inequality lowers the uniform upper bound to γ − Ndisp (N) ≤ 5/log N for all N ≥ 2 (and yields explicit planar thresholds). Third, a four-corner octagon cut sharpens the lattice area bound to R^2 + ^3 R + √(5), and we prove strict negative-definiteness of the pair-function Hessian at (φ⁻¹, φ⁻¹, ρ). Pure-integer Python and ISO C99 verifiers cross-check all bounds; a Lean 4.35.0 certificate is bundled but not executed in the packaging environment.

Open question. The exact asymptotic order of γ − Ndisp (N) remains open: for all N the bounds proved are of order 1/N from below and 1/log N from above, and a lower bound of order log N/N is proved only along a subsequence. It is also open whether the constant γ/(12log φ) in limsup (N)/(log N)(γ - Ndisp(N)) can be improved by other block-length sequences. Start here. Run python3 -I -B on verify_huang_2612_48008.py and inspect the odd-Fibonacci-block counts for k = 1, 2, 3 alongside the tangent-line certificate at t₀ = 283/1000.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_logarithmic-over-linear-dispersion-gap-improved.pdf](Jung_2026_logarithmic-over-linear-dispersion-gap-improved.pdf) | 153,996 | `d41e11dc0169e3baa4eca10afd467c315a4571bc616f38a6c9668e8706a119d6` | [Zenodo](https://zenodo.org/records/25875715/files/Jung_2026_logarithmic-over-linear-dispersion-gap-improved.pdf?download=1) |
| logarithmic-over-linear-dispersion-gap-improved-reproduction-1.0.5.zip | 183,942 | `cb5ad429ca4dfe31e1587998723f415c034be43a4dfa185b66efb7e3fc833f74` | [Zenodo](https://zenodo.org/records/25875715/files/logarithmic-over-linear-dispersion-gap-improved-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_huang_2612_48008.c`, `verify_huang_2612_48008.lean`, `verify_huang_2612_48008.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_huang_2612_48008.c` (-O0, -O3): `VERDICT=PASS_ALL_EXACT_PURE_INTEGER`
- `verify_huang_2612_48008.lean`: `'HuangDispersion.thm_22_plane_R0_gain' depends on axioms: [propext, Quot.sound]`
- `verify_huang_2612_48008.py` (-ISB, -ISBO): `VERDICT=PASS_ALL_EXACT_PURE_INTEGER`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2027-01-02 | [10.5281/zenodo.25875715](https://doi.org/10.5281/zenodo.25875715) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25867511](https://doi.org/10.5281/zenodo.25867511) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25851683](https://doi.org/10.5281/zenodo.25851683) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25840650](https://doi.org/10.5281/zenodo.25840650) |

## Cite

```bibtex
@misc{jung25840649,
  author = {Jung, Henry Chan},
  title = {Logarithmic-Over-Linear Dispersion Gap and Improved Rate Bounds on the Unit Square},
  year = {2027},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25875715}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
