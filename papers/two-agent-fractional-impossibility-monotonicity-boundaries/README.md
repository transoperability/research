# Two-Agent Fractional Impossibility and Monotonicity Boundaries for Indivisible Goods

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25867737](https://doi.org/10.5281/zenodo.25867737) · [All versions: 10.5281/zenodo.25867736](https://doi.org/10.5281/zenodo.25867736) · [Zenodo record](https://zenodo.org/records/25867737)

**Keywords:** fair allocation, indivisible goods, resource monotonicity, population monotonicity, fractional Pareto optimality, maximum Nash welfare, lexicographic round-robin, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Kawase, Mahara, Suksompong, and Sumita (arXiv:2612.50046v1) and Chakraborty, Schmidt-Kraepelin, and Suksompong (2021), we analyze four exact boundaries for monotone fair allocation of additive indivisible goods. First, we prove that for n = 2 agents and every integer k ≥ 1, no allocation rule satisfies EF_(k), fractional Pareto optimality (fPO), and resource-monotonicity under adaptive good arrivals: starting from g₀ = (4, 4) and adding k copies of (2, 3) forces the unique fPO dominating allocation to give all k + 1 goods to the initial holder of g₀, violating EF_(k), whereas integral PO, EF₁, and resource-monotonicity coexist at k = 1, m = 2. Second, on common bi-valued utilities {a, b} (0 < a < b, where EFX and EFX₀ coincide), we prove that at n = 3 no tie-breaking rule for maximum Nash welfare (MNW) is resource-monotone whenever a < b < 2a (via an adaptive fifth good), while at n = 2 under max-v₁ tie-breaking we establish the three-regime structure and verify 19,968 exact transitions across eight utility ratios with zero violations (a failure of MNW, not an impossibility for all EF₁ + PO rules at n = 3). Third, we prove that lexicographic round-robin fails even weak PO on the 2-agent, 4-good instance u₁ = (10, 7, 6, 5), u₂ = (10, 3, 2, 1), returning the unique outcome (16, 4) strictly dominated by (18, 10). Fourth, we prove a no-wasted-extra PO lemma and certify the exact pigeonhole and margin identities for strictly positive resource-monotonicity (n ≥ 3) and n = 9k fPO population-monotonicity (including the explicit fractional trade for b₂ = 0), while transparently scoping the intermediate-step score-lock argument under reallocation as open. All finite witnesses and algebraic identities are checked in a zero-floating-point Python script producing identical output under -I -B and -I -B -O.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| two-agent-fractional-impossibility-monotonicity-boundaries-reproduction-1.0.0.zip | 119,080 | `46e12060ada0309c5edea43e3be3e683ed27e4077c675a42489325223fa7a8bf` | [Zenodo](https://zenodo.org/records/25867737/files/two-agent-fractional-impossibility-monotonicity-boundaries-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_two-agent-fractional-impossibility-monotonicity-boundaries.pdf](Jung_2026_two-agent-fractional-impossibility-monotonicity-boundaries.pdf) | 104,017 | `67bbb1735dc1027080ead61ed72c471381de6c7954a48482e821678e9a7bd127` | [Zenodo](https://zenodo.org/records/25867737/files/Jung_2026_two-agent-fractional-impossibility-monotonicity-boundaries.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_fair_monotonicity.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED FAIR_MONOTONICITY_2612_50046`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25867737](https://doi.org/10.5281/zenodo.25867737) |

## Cite

```bibtex
@misc{jung25867736,
  author = {Jung, Henry Chan},
  title = {Two-Agent Fractional Impossibility and Monotonicity Boundaries for Indivisible Goods},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25867737}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
