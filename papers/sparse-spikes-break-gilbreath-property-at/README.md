# Sparse spikes break the Gilbreath property at linear scale

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25648028](https://doi.org/10.5281/zenodo.25648028) · [All versions: 10.5281/zenodo.25614214](https://doi.org/10.5281/zenodo.25614214) · [Zenodo record](https://zenodo.org/records/25648028)

**Keywords:** Gilbreath array, random difference array, absolute differences, Borel-Cantelli lemma, uniform inputs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Chase, Hunter, and Tao proved that the left diagonal of a random Gilbreath array eventually consists of zeros and ones when the input grows slowly enough and avoids concentration on separated sets. Their counterexample used exponentially large inputs. We give independent inputs that fail infinitely often almost surely even with the eventual bound X_n≤ n2-√(n2 (log_3 n+12log_4 n+log_5 n)), where log_(j) denotes the j-fold iterated logarithm. Each input is a fair choice between two adjacent integers. Between sparse large entries, ordinary fair bits generate a new independent binomial sum along the difference boundary. A large entry survives whenever this sum falls far enough below its mean. We also show that any linear coefficient below 1/2 rules out this uninterrupted-subtraction mechanism when every 2-separated set has mass at most 1/2, so that each input has fair parity. Finally, for the monotone uniform family of Chase, Hunter, and Tao, we show that for any unbounded nondecreasing function ψ there is a monotone nondecreasing f ≤ nψ(n) whose uniform inputs fail infinitely often almost surely, lowering their 2^(n + 1) failure scale to nψ(n), and note that non-monotone uniform inputs fail at n + 2ω(n). Both the critical linear coefficient in the general model and the smooth linear uniform case f(n) = Cn remain open.

Open question. Sign-reversing failures below n/2. Proposition (in the paper) rules out uninterrupted-subtraction failures for X_(n) ≤ δn with δ < 1/2 under the 2-separated mass bound 1/2. Can independent inputs with X_(n) ≤ δn for some δ < 1/2 still violate the Gilbreath property infinitely often almost surely through sign-reversing absolute differences?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sparse-spikes-break-gilbreath-property-at-reproduction-1.0.1.zip | 116,636 | `41a38ef6cde42cf19c5032d33d7551c053caae7ca7868a4f5baac0718d7ae9e1` | [Zenodo](https://zenodo.org/records/25648028/files/sparse-spikes-break-gilbreath-property-at-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_sparse-spikes-break-gilbreath-property-at.pdf](Jung_2026_sparse-spikes-break-gilbreath-property-at.pdf) | 101,259 | `2b323984dc4f56f5918123cd06f822cbc24d7cfe8ab16de398de0791ca0b4d49` | [Zenodo](https://zenodo.org/records/25648028/files/Jung_2026_sparse-spikes-break-gilbreath-property-at.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_gilbreath_linear_growth.py` (-ISB, -ISBO): `GILBREATH_LINEAR_GROWTH_PASS mode=full f2_words=8190 lb_cases=6476 mono_steps=184 nonmono_cases=8302 parity_words=2046`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25648028](https://doi.org/10.5281/zenodo.25648028) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614215](https://doi.org/10.5281/zenodo.25614215) |

## Cite

```bibtex
@misc{jung25614214,
  author = {Jung, Henry Chan},
  title = {Sparse spikes break the Gilbreath property at linear scale},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648028}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
