# Sparse spikes break the Gilbreath property at linear scale

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25742098](https://doi.org/10.5281/zenodo.25742098) · [All versions: 10.5281/zenodo.25614214](https://doi.org/10.5281/zenodo.25614214) · [Zenodo record](https://zenodo.org/records/25742098)

**Keywords:** Gilbreath array, random difference array, absolute differences, Borel-Cantelli lemma, uniform inputs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Chase, Hunter, and Tao proved that the left diagonal of a random Gilbreath array eventually consists of zeros and ones when the input grows slowly enough and avoids concentration on separated sets. Their counterexample used exponentially large inputs. We give independent inputs that fail infinitely often almost surely even with the eventual bound X_n≤ n2-√(n2 (log_3 n+12log_4 n+log_5 n)), where log_(j) denotes the j-fold iterated logarithm. Each input is a fair choice between two adjacent integers. Between sparse large entries, ordinary fair bits generate a new independent binomial sum along the difference boundary. A large entry survives whenever this sum falls far enough below its mean. We also show that any linear coefficient below 1/2 rules out this uninterrupted-subtraction mechanism under the full 2-separated anti-concentration hypothesis of Chase, Hunter, and Tao (mass at most 1 − ε for any fixed ε ∈ (0, 1/2]), establishing the critical coefficient δ(ε) = 1/2 across the entire range 0 < ε ≤ 1/2. Finally, for the monotone uniform family of Chase, Hunter, and Tao, we show that for every C > 1/2 there is a monotone nondecreasing f, with f(n) ≤ Cn for all n ≥ 2, whose uniform inputs fail infinitely often almost surely, lowering their 2^(n + 1) failure scale to a linear one. Both the critical linear coefficient in the general model and the behaviour of the uniform case f(n) = ⌊Cn⌋ for large C remain open.

Open question. Sign-reversing failures below n/2. Proposition (in the paper) rules out uninterrupted-subtraction failures for X_(n) ≤ δn with δ < 1/2 under the 2-separated mass bound 1 − ε for any fixed ε ∈ (0, 1/2]. Can independent inputs satisfying that mass bound, with X_(n) ≤ δn for some δ < 1/2, still violate the Gilbreath property infinitely often almost surely through sign-reversing absolute differences?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sparse-spikes-break-gilbreath-property-at-reproduction-1.0.5.zip |  | `2c7e126e43ef8ac25fae988b3f262df40169a2b6749d9ac916bb907b646fe45f` | [Zenodo](https://zenodo.org/records/25742098/files/sparse-spikes-break-gilbreath-property-at-reproduction-1.0.5.zip?download=1) |
| Jung_2026_sparse-spikes-break-gilbreath-property-at.pdf |  | `2b409d955e049534bb981bd9c55f2c595d2a21bd1a4991a3d6f20a49e06ed919` | [Zenodo](https://zenodo.org/records/25742098/files/Jung_2026_sparse-spikes-break-gilbreath-property-at.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_gilbreath_linear_growth.py` (-ISB, -ISBO): `GILBREATH_LINEAR_GROWTH_PASS mode=full f2_words=8190 lb_cases=6476 mono_steps=184 nonmono_cases=8302 parity_words=2046 l`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25742098](https://doi.org/10.5281/zenodo.25742098) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25738576](https://doi.org/10.5281/zenodo.25738576) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25735560](https://doi.org/10.5281/zenodo.25735560) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25733911](https://doi.org/10.5281/zenodo.25733911) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25648028](https://doi.org/10.5281/zenodo.25648028) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614215](https://doi.org/10.5281/zenodo.25614215) |

## Cite

```bibtex
@misc{jung25614214,
  author = {Jung, Henry Chan},
  title = {Sparse spikes break the Gilbreath property at linear scale},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25742098}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
