# Splitting a noise queue when the block count does not divide the length

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25547181](https://doi.org/10.5281/zenodo.25547181) · [All versions: 10.5281/zenodo.25523927](https://doi.org/10.5281/zenodo.25523927) · [Zenodo record](https://zenodo.org/records/25547181)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, splitting, noise queue, block count

## Abstract

Latent partitioning in FIFO-Diffusion (Kim, Kang, Choi, and Han, NeurIPS 2024; arXiv:2405.11473v4) divides an extended queue of n ⋅ f frames with monotonically increasing noise levels into n blocks of equal size f to narrow the within-block noise gap |σ_(τ_((k + 1)f)) − σ_(τ_(kf + 1))| appearing in their Theorem 3.3. We study the integer problem of splitting a queue of length f into n contiguous blocks when n need not divide f. (This case does not occur in the experiments of Kim et al.: their queue has length n ⋅ f, so for the Open-Sora Plan row of Table 4, with block size 17 and n = 4, it is 68 frames in four blocks of 17. In this note f denotes the total length being split.) Using a within-block sum of squared deviations (SSE) surrogate objective on an equally spaced linear schedule σ_(k) = ck (explicitly our own metric, not the ℓ_(∞) span in Kim et al.), we prove three exact results. First, balanced partitions (block sizes differing by at most 1) uniquely minimize SSE up to block ordering; moving one unit from a block of size b_(i) ≥ b_(j) + 2 to b_(j) lowers 12 SSE by exactly 3(b_(i) − b_(j) − 1)(b_(i) + b_(j)). Second, with f = qn + r (q ≥ 1, 0 ≤ r < n), the optimal normalized ratio satisfies R_(opt)(f, n) < 1/n² for every n ≥ 3 and every f ≥ n, while for n = 2 and every odd f = 2q + 1 ≥ 3 the exact equality R_(opt)(2q + 1, 2) = 1/4 holds. Third, dumping the remainder into the final block breaks the 1/n² threshold: at f = 18, n = 4 the balanced split (5, 5, 4, 4) gives 20/323 < 1/16, whereas the tail split (4, 4, 4, 6) gives 65/969 > 1/16. We also determine the exact boundary for the linear-schedule ℓ_(∞) max-gap ratio R_(∞)(f, n) = (⌈f/n⌉ − 1)/(f − 1), which equals 1/n if and only if r = 1, and give an explicit counterexample on σ_(k) = k² (f = 8, n = 2) showing that both measures strictly prefer the skewed split (5, 3) over the even split (4, 4).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_noise-queue-partition.pdf |  | `7cd812ce0885c1fdcdf68c5c04507423eb9dc83b7dae73f22ed9a49c02b600fa` | [Zenodo](https://zenodo.org/records/25547181/files/Jung_2026_noise-queue-partition.pdf?download=1) |
| noise-queue-partition-reproduction-1.0.1.zip |  | `800b040d7e5e75d0b0b1a0e003a7b390a0c4ae2a58e4c85c70e892b05af6bf96` | [Zenodo](https://zenodo.org/records/25547181/files/noise-queue-partition-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `raw`, `verify_queue_partition.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_queue_partition.py` (-ISB, -ISBO): `SUMMARY PASSED=23 FAILED=0 MUTATE=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547181](https://doi.org/10.5281/zenodo.25547181) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25523928](https://doi.org/10.5281/zenodo.25523928) |

## Cite

```bibtex
@misc{jung25523927,
  author = {Jung, Henry Chan},
  title = {Splitting a noise queue when the block count does not divide the length},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25547181}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
