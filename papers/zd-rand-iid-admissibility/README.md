# Is ZD-rand admissible on i.i.d. data? Yes for n ≤ 4, no for n ≥ 5

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25661740](https://doi.org/10.5281/zenodo.25661740) · [All versions: 10.5281/zenodo.25646268](https://doi.org/10.5281/zenodo.25646268) · [Zenodo record](https://zenodo.org/records/25661740)

**Keywords:** leave-one-out testing by betting, ZD-rand, admissibility, e-values, i.i.d. hypothesis testing, B2AGI, Transoperability, Theory of Transoperability, ToT, i.i.d.\ hypothesis testing

## Abstract

In Leave-One-Out Testing by Betting (arXiv:2612.40567v1, 24 December 2026), Francesco Orabona proves that the randomized test ZD-rand is admissible over independent, not necessarily identically distributed observations on [−a, ∞) (Theorem 11), and asks in Sections 7 and 10 whether ZD-rand remains admissible when both the level constraint and the power comparison are restricted to i.i.d. observations. We answer this question for every sample size n ≥ 1, every lower bound a > 0, and every significance level α ∈ (0, 1). First, for every n ≥ 5, ZD-rand is inadmissible under i.i.d. comparison: we construct an explicit symmetric test ψ̃ = ψ + η1_(A) (η > 0) that preserves level α under every i.i.d. mean-zero law on [−a, ∞) (consistent with Theorem 11, it is not level α for non-identical independent nulls) and strictly increases power against every i.i.d. alternative assigning positive mass to the witnessing intervals. The mechanism is a weighted AM–GM harvest of wasted wealth from two waste-bearing patterns whose count vectors average to that of the boosted sample, verified symbolically for all α ∈ (0, 1) and propagated to all n ≥ 5 by zero-padding. Second, for every n ≤ 4, ZD-rand is admissible under i.i.d. comparison: n = 1 follows directly from Theorem 11, a box rigidity lemma on [−a, b]^(n) with α(1 + b/a)^(n) ≤ 1 forces any dominating test to agree with ZD-rand on all samples with nonpositive maximum, and a signed lexicographic induction over (r, s, m_(top)) ∈ ℕ³ together with Lemmas 17–20 of Orabona closes all positive-maximum samples for n = 2, 3, 4. Keywords: leave-one-out testing by betting, ZD-rand, admissibility, e-values, i.i.d. hypothesis testing.

Open question. For n ≥ 5, does there exist a single symmetric test dominating ZD-rand that is itself admissible (and power-optimal) among all i.i.d.-valid level-α tests? Start here. Run python3 -I -B checks/check3_dominating_test_level.py, which evaluates the level and power of ψ̃ on 62 discrete laws per case, and look for the laws on which the level constraint is closest to equality.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_zd-rand-iid-admissibility.pdf |  | `f76ea2b5d085d88fa1f9755254ccc594f46fbc6897f43a44559e4ed2825ae743` | [Zenodo](https://zenodo.org/records/25661740/files/Jung_2026_zd-rand-iid-admissibility.pdf?download=1) |
| zd-rand-iid-admissibility-reproduction-1.0.3.zip |  | `c0e9c115750d27b3af315ade3aeaa5aef4415093e6fc5fb9dffb551ba7fe8c0b` | [Zenodo](https://zenodo.org/records/25661740/files/zd-rand-iid-admissibility-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `checks`, `checks_n2_4`, `paper`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `lean_hypothesis_check.lean`: `'ZDRandIID.T10_zero_padding_polynomial_invariance' does not depend on any axioms`
- `verify_zd_rand_iid_dichotomy_c99.c` (-O0, -O3): `STATUS=ALL_PASS`
- `zd_rand_iid_dichotomy.lean`: `'ZDRandIID.T10_zero_padding_polynomial_invariance' does not depend on any axioms`
- `check1_witness_grid.py` (-IB, -IBO): `ALL_GRID_PASS`
- `check2_symbolic_all_alpha.py` (-IB, -IBO): `-1 < m(u) < 0 < z < B on (0,11/8]: m>-1 iff 17u^3+6u^2+4u+10>0 (all coeffs >0): True`
- `check3_dominating_test_level.py` (-IB, -IBO): `ALL_LEVEL_CHECKS_PASS`
- `check4_combinatorics_n1_8.py` (-IB, -IBO): `index legend: 0 = -a, 1..s = interior values z_1 < ... < z_s, s+1 = B`
- `zd_rand_core.py`: `compiled, no output`
- `appendix_replay.py` (-IB, -IBO): `signed rows 811`
- `check1_box.py` (-IB, -IBO): `[]`
- `check2_probes.py` (-IB, -IBO): `(c) polarization exact on 340 tuples (zeros, repeats included): True`
- `check3_signed_induction.py` (-IB, -IBO): `earlier failure sample y=(z1,)*4 with z1<=0 has max<=0: in box [-1,b]^4 for every b>0 -> h(y)=0 by the box rigidity lemm`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25661740](https://doi.org/10.5281/zenodo.25661740) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25646875](https://doi.org/10.5281/zenodo.25646875) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25646269](https://doi.org/10.5281/zenodo.25646269) |

## Cite

```bibtex
@misc{jung25646268,
  author = {Jung, Henry Chan},
  title = {Is ZD-rand admissible on i.i.d. data? Yes for n ≤ 4, no for n ≥ 5},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25661740}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
