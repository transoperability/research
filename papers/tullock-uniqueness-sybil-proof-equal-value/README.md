# Tullock uniqueness for Sybil-proof and equal-value consolidation-proof block contests

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25840608](https://doi.org/10.5281/zenodo.25840608) · [All versions: 10.5281/zenodo.25827949](https://doi.org/10.5281/zenodo.25827949) · [Zenodo record](https://zenodo.org/records/25840608)

**Keywords:** Sybil-proof mechanisms, block production, Tullock contest, consolidation-proofness, EPIR, risk aversion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Li, Wang, and Cartlidge (arXiv:2612.21054v1) characterize partial-all-pay power contests (α, κ) for block-production rights, deriving the Sybil-proof frontier κ ≥ 2^(1/α) − 1, the risk-neutral minimum share q_*^RN=((α-1))/(1+(α-1)), and the uniqueness of Standard Tullock (α, κ) = (1, 1) for unbounded participation capacity. Answering three scoped questions from their Section 6, we prove: (1) across all monotone partial-all-pay score contests (f, κ), simultaneous Sybil-proofness and equal-value two-actor fixed-bid consolidation-proofness hold if and only if f(b) = cb and κ = 1 (with exact closed-form pooling gain ΔU_(pool) and threshold v_(pool) for power contests); (2) across all anonymous, bid-monotone, single-item EPIR+NPT mechanisms whose winning overbid payment against k identical high bids B is at least B, Sybil-proofness caps the combined share of any m sub-maximal bidders at b₀ < B by min(1,(B)/((k+1)(B-b_0))); and (3) the frontier κ ≥ 2^(1/α) − 1 remains universally Sybil-proof under every increasing concave utility, while minimum-share behavior splits: homothetic loss aversion raises q_*(λ)=(λ(α-1))/(1+λ(α-1)) (including κ̃ = λκ > 1), CARA induces complete market freeze above an explicit Z-threshold, and an m-indexed concave ruin-barrier family (u_(1, 4m), v = 2m + 2) at strictly Sybil-proof (α, κ) = (2, 1/2) admits all-active symmetric m-actor PNEs with share 1/m → 0.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tullock-uniqueness-sybil-proof-equal-value-reproduction-1.0.1.zip |  | `3bd13f9f3d251286b1e533be12353819a3cbf870623655b25408b78e658d6755` | [Zenodo](https://zenodo.org/records/25840608/files/tullock-uniqueness-sybil-proof-equal-value-reproduction-1.0.1.zip?download=1) |
| Jung_2026_tullock-uniqueness-sybil-proof-equal-value.pdf |  | `849be80d971ecfeb2d1c8e2a764e72fe788b712d3662060cdc6aff8903b22ce9` | [Zenodo](https://zenodo.org/records/25840608/files/Jung_2026_tullock-uniqueness-sybil-proof-equal-value.pdf?download=1) |

## Machine check before release

- `verify_sybil_epir_pooling_risk.py` (-ISB, -ISBO): `ALL_CHECKS_PASS 7/7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25840608](https://doi.org/10.5281/zenodo.25840608) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25827950](https://doi.org/10.5281/zenodo.25827950) |

## Cite

```bibtex
@misc{jung25827949,
  author = {Jung, Henry Chan},
  title = {Tullock uniqueness for Sybil-proof and equal-value consolidation-proof block contests},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25840608}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
