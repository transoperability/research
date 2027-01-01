# Diameter-two families of permutations in the Ulam metric: a linear bound outside cylinders and balls

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25643150](https://doi.org/10.5281/zenodo.25643150) · [All versions: 10.5281/zenodo.25643149](https://doi.org/10.5281/zenodo.25643149) · [Zenodo record](https://zenodo.org/records/25643150)

**Keywords:** Ulam metric, permutation anticode, diametric problem, longest common subsequence, lifted balls, extremal combinatorics, computer-assisted proof, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let S_(n) carry the Ulam distance d(u, v) = n − LCS(u, v), and call a family of diameter at most d lifted if it lies in a lifted ball H(C, π, r) with |C|+2r = d in the sense of Sun, Zhao, and Ge. At diameter two, the lifted balls are precisely the two-symbol cylinders (size n(n − 1)) and the unit balls (size (n − 1)² + 1). We establish three results. First, by separating aligning and non-aligning candidate sets in Proposition 4.1 of Sun, Zhao, and Ge, we obtain a strictly smaller constant Θ_(d)^(′) < Θ_(d) for every diameter d ≥ 2 (reducing Θ₂ = 856 to 408 and Θ₃ = 17640 to 7272). Second, by a computer-assisted proof that reduces all n ≥ 5 to a finite census of five-segment codes, we prove that every diameter-at-most-two family lying in no cylinder and no unit ball has at most 32n − 26 members; this beats the quadratic bound C(n, 2) + 35 of Fathi’s unrefereed preprint from n = 64 onward. Because 32n − 26 invokes two lemmas from that unrefereed preprint, we also record the weaker bound 84n − 21 resting solely on Lemma 3.6 of Sun, Zhao, and Ge. Third, combining exhaustive computation for 5 ≤ n ≤ 9 with Fathi’s Theorem 18.23 for n ≥ 10, we conclude that for every n ≥ 6 the largest diameter-two families outside cylinders are precisely the unit balls, of size (n − 1)² + 1 (at n = 5 the maximum is 18). No formal proof-assistant certificate accompanies this release.

Open question. Is 6(n − 2) the largest size of a diameter-two family lying in no lifted ball for every n ≥ 5, attained for n ≥ 6 only by the gap families of Section (in the paper)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| ulam-diameter-two-linear-bound-reproduction-1.0.0.zip | 167,414 | `7132425d5560006f1de87cbbfc844d20178dad208b7a5e8620f93c9e682d3ec3` | [Zenodo](https://zenodo.org/records/25643150/files/ulam-diameter-two-linear-bound-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_ulam-diameter-two-linear-bound.pdf](Jung_2026_ulam-diameter-two-linear-bound.pdf) | 126,555 | `c20f0d779cd26feb18801545d6d711e91261ee8e20d4556fcc463133f23118a8` | [Zenodo](https://zenodo.org/records/25643150/files/Jung_2026_ulam-diameter-two-linear-bound.pdf?download=1) |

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
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25643150](https://doi.org/10.5281/zenodo.25643150) |

## Cite

```bibtex
@misc{jung25643149,
  author = {Jung, Henry Chan},
  title = {Diameter-two families of permutations in the Ulam metric: a linear bound outside cylinders and balls},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25643150}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
