# Diameter-two families in the Ulam metric: linear bound outside lifted balls

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25737799](https://doi.org/10.5281/zenodo.25737799) · [All versions: 10.5281/zenodo.25643149](https://doi.org/10.5281/zenodo.25643149) · [Zenodo record](https://zenodo.org/records/25737799)

**Keywords:** Ulam metric, permutation anticode, diametric problem, longest common subsequence, lifted balls, extremal combinatorics, computer-assisted proof, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let S_(n) carry the Ulam distance d(u, v) = n − LCS(u, v), and call a family of diameter at most d lifted if it lies in a lifted ball H(C, π, r) with |C|+2r = d in the sense of Sun, Zhao, and Ge. At diameter two, the lifted balls are precisely the two-symbol cylinders (size n(n − 1)) and the unit balls (size (n − 1)² + 1). We establish three results. First, by separating aligning and non-aligning candidate sets in Proposition 4.1 of Sun, Zhao, and Ge, we obtain a strictly smaller constant Θ_(d)^(′) < Θ_(d) for every diameter d ≥ 2 (reducing Θ₂ = 856 to 408 and Θ₃ = 17640 to 7272). Second, we reduce all n ≥ 5 to a finite census of five-segment codes (173,864 box pairs and 66,984 slope cases) targeting the bound 32n − 26 outside both cylinders and unit balls (which beats the quadratic bound C(n, 2) + 35 of Fathi’s unrefereed preprint from n = 64 onward). This archive replays the quick trial (exceptional_census.c 3 3 0 1: n ≤ 17 and 12,112 slope cases, no violation), while the full 16-part census output (exceptional_census.c 7 5 i 16, i = 0, …, 15) with per-part digests and run times remains pending archived replay. Moreover, 32n − 26 relies on Lemmas 4.5 and 9.10 of that unrefereed preprint; relying solely on Lemma 3.6 of Sun, Zhao, and Ge yields the weaker target 84n − 21, which would give stability of unit balls only from n ≥ 86 (the target 32n − 26 would give it from n ≥ 34, and Fathi’s Theorem 18.23 gives it from n ≥ 10). Third, using exhaustive computation for 5 ≤ n ≤ 9 (verified in this archive via check_small_orders.py 7 9) together with Fathi’s Theorem 18.23 for n ≥ 10, every diameter-two family outside cylinders has size at most (n − 1)² + 1 for n ≥ 6 (18 at n = 5). No formal proof-assistant certificate accompanies this release.

Open question. Is 6(n − 2) the largest size of a diameter-two family lying in no lifted ball for every n ≥ 5, attained for n ≥ 6 only by the gap families of Section (in the paper)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_ulam-diameter-two-linear-bound.pdf |  | `21169269d2901af34aed96f9a57ea5700f124fa650bacf2992e99ed9e6b5aa38` | [Zenodo](https://zenodo.org/records/25737799/files/Jung_2026_ulam-diameter-two-linear-bound.pdf?download=1) |
| ulam-diameter-two-linear-bound-reproduction-1.0.4.zip |  | `cce16cbe4b54c49820e90fd8ba87ec8ca7648cad6f34939952cabb3d9e7450e7` | [Zenodo](https://zenodo.org/records/25737799/files/ulam-diameter-two-linear-bound-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `code`, `ulam-diameter-two-linear-bound-1.0.0.tex`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `direct_count.c`: `compiled, no output`
- `exceptional_census.c` (-O0, -O3): `cylinders=4 midpoints=4 occurs`
- `check_small_orders.py` (-ISB, -ISBO): `ALL CHECKS PASSED`
- `threshold_constants.py` (-ISB, -ISBO): `bound 32n-26: below n(n-1) from n=33, below (n-1)^2+1 from n=34, below C(n,2)+35 from n=64`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25737799](https://doi.org/10.5281/zenodo.25737799) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25726975](https://doi.org/10.5281/zenodo.25726975) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25714753](https://doi.org/10.5281/zenodo.25714753) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25653226](https://doi.org/10.5281/zenodo.25653226) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25643150](https://doi.org/10.5281/zenodo.25643150) |

## Cite

```bibtex
@misc{jung25643149,
  author = {Jung, Henry Chan},
  title = {Diameter-two families in the Ulam metric: linear bound outside lifted balls},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25737799}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
