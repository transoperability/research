# A Burnt-Pancake Proof of the 2gn Bound, Sharpness Threshold n=5, and Two-Strip Family Count

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25643851](https://doi.org/10.5281/zenodo.25643851) · [All versions: 10.5281/zenodo.25643850](https://doi.org/10.5281/zenodo.25643850) · [Zenodo record](https://zenodo.org/records/25643851)

**Keywords:** pancake sorting, prefix reversals, gap heuristic, gap defect, burnt pancake group, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a pancake stack π ∈ S_(n) with Helmert gap count g_(n)(π) and optimal prefix-reversal distance d(π), the bound d(π) ≤ 2 g_(n)(π) is due to Fischer and Ginzinger (ESA 2005, LNCS 3669,415–425, doi:10.1007/11561071_38), and the stacks admitting no one- or two-flip gap reduction were classified by Valenzano and Yang (SoCS 2017, Theorem 5.2). In this short note, we present an alternative, self-contained proof of d(π) ≤ 2 g_(n)(π) (equivalently, gap defect ε_(n)(π) = d(π) − g_(n)(π) ≤ g_(n)(π)) via signed strip contraction to the burnt-pancake group B_(g) (g = g_(n)(π)): we show that for g ≥ 2, (−1, −2, …, −g) is the unique full-gap state in B_(g) admitting no one-flip or two-flip gap reduction, and that the alternating sequence (B_(g − 1), B_(g))^(g) of length 2g sorts it via g signed cyclic right-shifts. We also record the exact sharpness threshold n = 5 in S_(n) (for 1 ≤ n ≤ 4 and g_(n)(π) ≥ 1, d(π) < 2 g_(n)(π) holds strictly) and count the two-strip equality family ℱ_(n, 2) = {rev (1..a) ∥ rev (a + 1..b) ∥ (b + 1..n): 2 ≤ a ≤ b − 3, 5 ≤ b ≤ n} of exact cardinality C(n − 3, 2) for every n ≥ 5, where d(π) = 4 = 2 g_(n)(π). Exhaustive pure-integer breadth-first search across all 46,232 permutations in S₂ ∪ ⋯ ∪ S₈ and all 4,282 signed permutations in B₁ ∪ ⋯ ∪ B₅ confirms zero violations and tabulates exact counts of d = 2g and two-step non-reducible stacks.

Open question. Exact enumeration of d(π) = 2 g_(n)(π) for all n. Beyond the two-strip family ℱ_(n, 2) of size C(n − 3, 2), what is the exact closed-form count of all π ∈ S_(n) achieving d(π) = 2 g_(n)(π) (sequence 0, 0, 0, 1, 3, 9, 21, … for n = 2, …, 8)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| burnt-pancake-proof-2gn-bound-sharpness-reproduction-1.0.0.zip |  | `a6ff613390f92a0f86955abae9b1c6133ff92dc986d558807ab6a868f5363427` | [Zenodo](https://zenodo.org/records/25643851/files/burnt-pancake-proof-2gn-bound-sharpness-reproduction-1.0.0.zip?download=1) |
| Jung_2026_burnt-pancake-proof-2gn-bound-sharpness.pdf |  | `81dd507d90e3caa0cdddd49c1c56e7254bb9d63d578cc50a8e1ad4db44a11df6` | [Zenodo](https://zenodo.org/records/25643851/files/Jung_2026_burnt-pancake-proof-2gn-bound-sharpness.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `GLOBAL_GAP_BOUND_PASS perms=46232 burnt=4282 max_eps=0,1,1,2,2,3,3 eq2g=0,0,0,1,3,9,21 fail2=0,0,0,1,4,10,21 bdiam=1,4,6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25643851](https://doi.org/10.5281/zenodo.25643851) |

## Cite

```bibtex
@misc{jung25643850,
  author = {Jung, Henry Chan},
  title = {A Burnt-Pancake Proof of the 2gn Bound, Sharpness Threshold n=5, and Two-Strip Family Count},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25643851}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
