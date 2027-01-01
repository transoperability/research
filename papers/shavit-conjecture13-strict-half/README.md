# The Strict Half of Shavit's Conjecture 13 at All Rational Weights

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25770021](https://doi.org/10.5281/zenodo.25770021) · [All versions: 10.5281/zenodo.25554891](https://doi.org/10.5281/zenodo.25554891) · [Zenodo record](https://zenodo.org/records/25770021)

**Keywords:** weighted mean equation, Hyers-Ulam stability, stability constant, cheap-run bound, Cantor gap set, rational weights, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We prove the strict half of Conjecture 13 in Adam Y. Shavit’s study of sharp stability constants for the weighted mean equation on an interval (arXiv:2612.31835v1, 19 Dec 2026) at every rational weight t ∈ (0, (1)/(2)). In Appendix H of that work, Shavit established Lemma 14 and Theorem 16, which yield the strict half of Conjecture 13 at rational weights except in a single unresolved configuration: a symmetric connected component of the gap set J on which both full-depth return maps have a fixed point. We eliminate this configuration completely in three elementary steps. First, for every real weight t ∈ (0, (1)/(2)), we prove that J has at most one symmetric component; whenever it exists, it contains (1)/(2), its cheap policy words are uniquely forced to A^(m) and D^(m), and its endpoint difference equals P_(m)(t) = (1 − t)t^(m) + 2t − 1. Second, we prove an exact dichotomy on this symmetric component: the two inner return maps satisfy y_(B)(z) − y_(C)(z) ≡ P_(m)(t)/((1 − t)t^(m)) and y_C((1)/(2)) + y_B((1)/(2)) = 1, so whenever P_(m)(t) ≠ 0, the lower full-depth branch stays at or below (1)/(2) throughout the closed component and moves every point strictly left by at least |P_(m)(t)|/(2(1 − t)t^(m)) > 0, excluding any fixed point on the closure. Third, for every rational t = a/d ∈ (0, (1)/(2)) in lowest terms and every m ≥ 0, we show P_(m)(a/d) ≠ 0 via the congruence d^(m + 1)P_(m)(a/d) ≡ −a^(m + 1) (mod d) (equivalently, Gauss’s rational root theorem), yielding the explicit rational separation lower bound 1/(2(d − a)a^(m)). Combining these results with Shavit’s Lemma 14 and Theorem 16 proves the strict half of Conjecture 13 unconditionally for all rational t ∈ (0, (1)/(2)). Finally, we prove that the rationality hypothesis in the symmetric-component dichotomy is sharp: for each m ≥ 1, P_(m) has a unique irrational algebraic root t_m^ ∈ (0, (1)/(2)) (starting at t_1^ = (3-√(5))/2), at which m_(g)(t_(m)^(*)) = m, the gap set J consists solely of the symmetric component, both return maps coincide identically and fix (1)/(2), and the escape sets of Proposition 15 never become empty. The tight half of Conjecture 13 (sup W ≥ V_(m)), the exact stability constant C_b((1)/(5)), and the value of sup W at the irrational weights t_(m)^(*) remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| shavit-conjecture13-strict-half-reproduction-1.0.3.zip |  | `2a84111ac23f924b64b8b880e044d91c77319b86d6f373edfee2fc87ee4acec4` | [Zenodo](https://zenodo.org/records/25770021/files/shavit-conjecture13-strict-half-reproduction-1.0.3.zip?download=1) |
| Jung_2026_shavit-conjecture13-strict-half.pdf |  | `3f50d6b53d4215b3516ed5dd03acaff5e5bb2a17226b03b36c8be04838eae0cd` | [Zenodo](https://zenodo.org/records/25770021/files/Jung_2026_shavit-conjecture13-strict-half.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ShavitConjecture13.lean`: `'ShavitConjecture13.golden_ratio_m1_exact_and_bracket' does not depend on any axioms`
- `verify_shavit_conjecture13.py` (-ISB, -ISBO): `SHAVIT_CONJ13_VERIFIER_PASS weights=197 sym=142 pairs=339 sep=142 mod=6176 brackets=9(0.3819660112..0.4995154915)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25770021](https://doi.org/10.5281/zenodo.25770021) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25649158](https://doi.org/10.5281/zenodo.25649158) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25555487](https://doi.org/10.5281/zenodo.25555487) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25554892](https://doi.org/10.5281/zenodo.25554892) |

## Cite

```bibtex
@misc{jung25554891,
  author = {Jung, Henry Chan},
  title = {The Strict Half of Shavit's Conjecture 13 at All Rational Weights},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25770021}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
