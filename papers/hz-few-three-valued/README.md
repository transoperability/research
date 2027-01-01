# Approximate Equilibria for Hylland–Zeckhauser Markets with Few Three-Valued Buyers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-28 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25708098](https://doi.org/10.5281/zenodo.25708098) · [All versions: 10.5281/zenodo.25596086](https://doi.org/10.5281/zenodo.25596086) · [Zenodo record](https://zenodo.org/records/25708098)

**Keywords:** Hylland-Zeckhauser market, approximate equilibrium, submodular price floor, three-valued utilities, market equilibrium, rational equilibrium, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Panageas, Shein, Taherijam, and Vazirani (arXiv:2610.35848v2, 3 November 2026; v1, 26 October 2026) prove that computing a normalized additive ε-equilibrium in Hylland–Zeckhauser (HZ) markets with three-valued utilities {0, a, 1} is PPAD-hard when all N buyers may use all three values, while the bi-valued case (k = 0) is polynomial-time solvable. Their Section 7 open problem asks whether, when only k buyers use all three values in {0, a, 1} and all remaining buyers use at most two, a normalized additive ε-equilibrium can be computed in time polynomial in N and 1/ε for every fixed k. We develop a submodular price-floor reduction based on the potential (p) = ∑_j=1^N p_j - ∑_i>k' g(min_j ∈ S_i p_j) (omitting constant-utility bi-valued buyers) and prove complete lattice stability properties—monotonicity, additive 1-Lipschitz stability, and multiplicative subhomogeneity—together with a max-weight closure oracle and an exact equilibrium-price representation theorem showing that every exact equilibrium (p, x) with cheapest optimal bundles remains an exact equilibrium when p is replaced by p^(min)(L(q)) (). For every fixed k ≥ 1 and ε ∈ (0, 1), discretizing the 2k threshold parameters in [0, N] with step ε yields a grid of size (⌈N/ε⌉ + 1)^(2k) and an algorithm running in time (⌈N/ε⌉ + 1)^(2k) poly(N, log (1/ε)) (), which is polynomial in N and 1/ε for every fixed k (with degree depending on k). This is consistent with PPAD-hardness, which requires k = N. The stronger goal f(k) poly(N, 1/ε) remains open. For k = 1, we conjecture (Conjecture [conj:k1]) that every k = 1 market with rational a ∈ (0, 1) has a rational exact equilibrium of the form p^(min)(L(q)), outline a four-regime case analysis over breakpoints in {r/s, r/(as)}, and certify the claim on all 40/40 finite k = 1 markets tested. Not all equilibria need be rational or unique, as illustrated by a 4 × 4 witness having a continuum of exact equilibria with every p₃ ∈ [2/3, 1]. All companion Python and C verifiers check finite instances and identities only (60/60 identical in Python and C; 11/11 independent checks with 5/5 mutations rejected in captured logs).

Open question. Degree-independent running time: Does there exist an algorithm running in time f(k) poly(N, 1/ε), where the polynomial degree is independent of k (the second goal of [cited in the paper])?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_hz-few-three-valued.pdf |  | `68db179248ca5c82e384941f59fde7c0a8bced4803021373920934af3953452d` | [Zenodo](https://zenodo.org/records/25708098/files/Jung_2026_hz-few-three-valued.pdf?download=1) |
| hz-few-three-valued-reproduction-1.0.2.zip |  | `00e8d0828d5164e4b34e9f527c87de3fa19fc9a3feaa21046babeac0a4a1be24` | [Zenodo](https://zenodo.org/records/25708098/files/hz-few-three-valued-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `VaziraniHZFewThreeValued.lean`: `'VaziraniHZFewThreeValued.thm16_k2_cubic_no_rational_root' does not depend on any axioms`
- `verify_hz_few_three_valued_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_hz.py` (-ISB, -ISBO): `STATUS=PASS`
- `verify_hz_few_three_valued.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25708098](https://doi.org/10.5281/zenodo.25708098) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652252](https://doi.org/10.5281/zenodo.25652252) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25596087](https://doi.org/10.5281/zenodo.25596087) |

## Cite

```bibtex
@misc{jung25596086,
  author = {Jung, Henry Chan},
  title = {Approximate Equilibria for Hylland–Zeckhauser Markets with Few Three-Valued Buyers},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25708098}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
