# Conjectured Exact Small-p Transient Classification and Quadratic Colength Deficit for the Numerical Semigroup Family ⟨ x, x-d, x-1, x+1 ⟩ (certified for d ≤ 25)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25603983](https://doi.org/10.5281/zenodo.25603983) · [All versions: 10.5281/zenodo.25467807](https://doi.org/10.5281/zenodo.25467807) · [Zenodo record](https://zenodo.org/records/25603983)

**Keywords:** numerical semigroup, canonical trace, colength deficit, minimal generators, small-p transient, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For d ≥ 2 and p ≥ 4, set x = pd + 2 and consider S(p, d) = ⟨x, x − d, x − 1, x + 1⟩ with periodic decomposition p − 3 = q(d + 1) + r (q ≥ 0, 0 ≤ r ≤ d). Earlier work established exact asymptotic (q ≥ 1) formulas for the canonical trace colength colen (S(p, d)) = |S(p, d) tr (S(p, d))| and minimal S(p, d)-module generator count μ(tr (S(p, d))), noting isolated transient discrepancies at q = 0 beginning at d = 7. Here we determine the entire initial period q = 0 (p = 3 + r, 1 ≤ r ≤ d) exhaustively for d ∈ {2, …, 25} (324 instances) and conjecture exact closed forms for every d ≥ 2 (no analytic proof for d > 25 is given). The colength deficit Δ(d, r) = colen_(asym)(3 + r, d) − colen (S(3 + r, d)) is always nonnegative, vanishes identically for r ≥ d − 5, and grows quadratically as Θ(d²/8) in the interior via exact piecewise-quadratic formulas whose right tails depend on d only through s = d − r and the parity of d—coinciding verbatim across odd and even d at every odd s ≥ 7. Meanwhile, the initial-period generator count shifts by at most ±1 on explicit residue intervals, giving the uniform bounds μ(tr (S(p, d))) ≤ 9 (all d ≤ 25) and μ(tr (S(p, d))) ≤ 6 (odd d ≤ 25) for every p ≥ 4 with d ≤ 25 (conditional on the q ≥ 1 asymptotic formulas of, whose proof status is stated there; q = 0 is computer-verified exhaustively for d ≤ 25). All closed-form laws are conjectured for all d ≥ 2 (no analytic proof is given) and verified directly by pure-integer bitmask computation across all 324 initial-period instances with d ∈ {2, …, 25}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-small-p-transient-classification-quadratic-reproduction-1.0.3.zip |  | `45ca379f27c67d09e7136bf80857911baf55a2a0464f529a519606fe4f131da2` | [Zenodo](https://zenodo.org/records/25603983/files/exact-small-p-transient-classification-quadratic-reproduction-1.0.3.zip?download=1) |
| Jung_2026_exact-small-p-transient-classification-quadratic.pdf |  | `6e83ddccac31dca46b2ec36f5f459b69dacac91149339ce05398e53655654596` | [Zenodo](https://zenodo.org/records/25603983/files/Jung_2026_exact-small-p-transient-classification-quadratic.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq66.py` (-ISB, -ISBO): `SUMMARY: 8/8 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25603983](https://doi.org/10.5281/zenodo.25603983) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553581](https://doi.org/10.5281/zenodo.25553581) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25512497](https://doi.org/10.5281/zenodo.25512497) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467808](https://doi.org/10.5281/zenodo.25467808) |

## Cite

```bibtex
@misc{jung25467807,
  author = {Jung, Henry Chan},
  title = {Conjectured Exact Small-p Transient Classification and Quadratic Colength Deficit for the Numerical Semigroup Family ⟨ x, x-d, x-1, x+1 ⟩ (certified for d ≤ 25)},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25603983}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
