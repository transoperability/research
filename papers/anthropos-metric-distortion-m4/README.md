# Uniform two-candidate lotteries in four-candidate elections: a 29/10 distortion bound under the one-third plurality cap

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-09 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.24984752](https://doi.org/10.5281/zenodo.24984752) · [All versions: 10.5281/zenodo.24779379](https://doi.org/10.5281/zenodo.24779379) · [Zenodo record](https://zenodo.org/records/24984752) · [한국어](README_KO.md)

**Keywords:** metric distortion, social choice, uniform lotteries, Weighted Veto, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Cai, Gao, Ramakrishnan and Wang conjectured that some rule always selects a uniform lottery on at most two candidates with metric distortion 3-Ω(1), as stated by Seddighin and Seddighin. We study four candidates. When the maximum plurality share is at most 1/3, a polynomial-time selector chooses such a lottery with metric distortion at most 29/10. We obtain this bound by restricting cost comparisons to triples and evaluating seven star rays on each triple. The Lean 4 kernel checks the metric reduction, and a Python program verifies 4,779 integer Farkas certificates and replays the LRAT refutation. Seddighin and Seddighin give a below-three guarantee with possibly unequal probabilities on two candidates. Above the cap, a suitably chosen target distribution in their weighted veto lemma gives an equal-weight lottery with distortion at most 1/r for r≤(3-√5)/2 and at most 3-r for larger r. Every four-candidate profile therefore has an equal-weight lottery with distortion strictly below 3, but the bound tends to 3 as r decreases to 1/3, so the four-candidate case of the conjecture remains open. Closing the interval just above 1/3, lowering 29/10 under the cap and treating five or more candidates remain open.
Version note. This version restores the DOI of a record cited in the paper, which the previous version had replaced by this record's own DOI by mistake. The text, proofs and replay files are otherwise unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_anthropos-metric-distortion-m4.pdf](Jung_2026_anthropos-metric-distortion-m4.pdf) | 106,960 | `md5:eba31319e6f311c26c39a841459d2d58` | [Zenodo](https://zenodo.org/records/24984752/files/Jung_2026_anthropos-metric-distortion-m4.pdf?download=1) |
| anthropos-metric-distortion-m4-1.0.3.zip | 354,300 | `md5:57e2a0438d73a5546264902828f24889` | [Zenodo](https://zenodo.org/records/24984752/files/anthropos-metric-distortion-m4-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `inputs`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-09 | [10.5281/zenodo.24984752](https://doi.org/10.5281/zenodo.24984752) |
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24981252](https://doi.org/10.5281/zenodo.24981252) |
| 1.0.1 | 2026-12-07 | [10.5281/zenodo.24938747](https://doi.org/10.5281/zenodo.24938747) |
| 1.0.0 | 2026-12-03 | [10.5281/zenodo.24779380](https://doi.org/10.5281/zenodo.24779380) |

## Cite

```bibtex
@misc{jung24779379,
  author = {Jung, Henry Chan},
  title = {Uniform two-candidate lotteries in four-candidate elections: a 29/10 distortion bound under the one-third plurality cap},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24984752}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
