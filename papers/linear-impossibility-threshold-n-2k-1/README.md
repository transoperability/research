# Linear Impossibility Threshold for Equal-Share k-Sharing Exact Maximin Share

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25818073](https://doi.org/10.5281/zenodo.25818073) · [All versions: 10.5281/zenodo.25770757](https://doi.org/10.5281/zenodo.25770757) · [Zenodo record](https://zenodo.org/records/25818073)

**Keywords:** maximin share, cost-sensitive sharing, equal-share costs, fair division, base-Q rigidity, tensor construction, B2AGI, Transoperability, Theory of Transoperability, ToT, base-$Q$ rigidity

## Abstract

Under additive valuations and equal-share k-sharing costs c(s) = 1 − 1/s, Wong, Luan, and Biswas (arXiv:2612.40088v1) established exact maximin share (MMS) impossibility for n ≥ (k + 1)² agents via a two-dimensional (n × n) matrix construction, while leaving the pairwise cases k = 2, n ∈ {5, 6, 7, 8} and the band ⌊√(n)⌋ - 1 < k < n/2 open. We prove a linear impossibility threshold: for every integer k ≥ 1 and every n ≥ 2k + 1, a strictly positive additive instance on n^(2k + 1) goods admits no equal-share k-sharing exact MMS allocation (). This closes all four open cases k = 2, n ∈ {5, 6, 7, 8}—yielding a complete pairwise dichotomy (universal existence iff n ≤ 4)—and, combined with the even-n equal-share existence theorem of Salavcova, Černý, and Biswas, gives a zero-gap dichotomy for every even n = 2m (universal existence iff k ≥ m). We also recover classical 1-out-of-3 MMS non-existence inside the same tensor family at d = 3. On the barrier side, we prove that the matrix construction of cannot be pushed below its quadratic threshold n ≥ (k + 1)², by constructing explicit zero-hybrid exact allocations for it at n = k² + 2k for every k ≥ 1 and exact allocations for all 30 type splits for k = 2, n ∈ {5, 6, 7, 8} (). Finally, within the balanced-count lexicographic tensor family we show that balancing maximizes the counting margin and compute, for k = 2 and 5 ≤ n ≤ 9, the least dimension at which the counting argument applies (). The range m + 1 ≤ k ≤ n − 1 for odd n = 2m + 1 ≥ 5 is not settled here (existence is trivial for k ≥ n and known for n = 3, k = 2), and neither is the exact value of the pairwise cost threshold, which lies in [1/3, 1/2).

Open question. Odd-n upper half (n = 2m + 1 ≥ 5, m + 1 ≤ k ≤ n − 1). Does every additive instance with n = 5 agents admit an equal-share 3-sharing exact MMS allocation? More generally, for odd n = 2m + 1 ≥ 5, what is the least k ∈ {m + 1, …, n} guaranteeing existence?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| linear-impossibility-threshold-n-2k-1-reproduction-1.0.2.zip |  | `76f03330c72f66beb7fee733c06b8386075678c931af425d20d5d2290a4acebd` | [Zenodo](https://zenodo.org/records/25818073/files/linear-impossibility-threshold-n-2k-1-reproduction-1.0.2.zip?download=1) |
| Jung_2026_linear-impossibility-threshold-n-2k-1.pdf |  | `a6246c620c4b4a7303c3c653781fd06c6310547127423259765a7c8cffa214ce` | [Zenodo](https://zenodo.org/records/25818073/files/Jung_2026_linear-impossibility-threshold-n-2k-1.pdf?download=1) |

## Machine check before release

- `verify_wong_luan_biswas_2612_40088_mms_sharing.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_wong_luan_biswas_2612_40088_mms_sharing.lean`: `'WongLuanBiswasMmsSharing.thm16_d2_exact_mms_k3_n15_canonical' depends on axioms: [propext]`
- `verify_wong_luan_biswas_2612_40088_mms_sharing.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25818073](https://doi.org/10.5281/zenodo.25818073) |
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25776236](https://doi.org/10.5281/zenodo.25776236) |
| 1.0.0 | 2026-12-30 | [10.5281/zenodo.25770758](https://doi.org/10.5281/zenodo.25770758) |

## Cite

```bibtex
@misc{jung25770757,
  author = {Jung, Henry Chan},
  title = {Linear Impossibility Threshold for Equal-Share k-Sharing Exact Maximin Share},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25818073}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
