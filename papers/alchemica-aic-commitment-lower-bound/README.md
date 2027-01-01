# Mark counting and Lyapunov drift for a leaky antithetic integral controller

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.24985181](https://doi.org/10.5281/zenodo.24985181) · [All versions: 10.5281/zenodo.24792074](https://doi.org/10.5281/zenodo.24792074) · [Zenodo record](https://zenodo.org/records/24985181) · [한국어](README_KO.md)

**Keywords:** stochastic reaction networks, commitment depth, antithetic integral control, Foster–Lyapunov drift, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the irreversible-expression problem stated in Section 7.2, Problem (3), of Peng, Deng and Zou, the leaky antithetic integral controller with irreversible pairwise annihilation has a polynomial Lyapunov function but falls outside both of their lifetime theorems. We prove a nonpositive annihilation increment for every natural-number power of V(z)=1+z_1+z_2 and a linear drift bound. A uniform bound on the integrated mark intensity up to return gives a depth-k lifetime lower bound at a fixed reference state: separating marked and unmarked departures gives a bound of order ε^k on the departure rate times the exit probability. At depth one a single marked exit of rate ε has exit probability one; adding one unmarked return gives exit probability 1/9 and an encoded value 8/9 at ε=1/8, which is not an integer. Exact rational solutions of the backward equations give eight mean exit times for chains capped at four molecules, at depths k∈{1,2} and ε∈{1/8,1/16,1/32,1/64}, all meeting ε^kET≥1; the switch in these chains is autonomous, so the values equal those of the switch alone. Lean 4.35.0 checks the two drift inequalities over the natural numbers and the two conditional arithmetic implications. Peng, Deng and Zou settle the case of a finite S whose only closed Q_0 class is C (Theorem 2.3) and the weakly reversible case (Theorem 4.1); the bound at an unrestricted reference state stays open.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_alchemica-aic-commitment-lower-bound.pdf](Jung_2026_alchemica-aic-commitment-lower-bound.pdf) | 127,353 | `md5:370e30eef227345618cb86100e451eae` | [Zenodo](https://zenodo.org/records/24985181/files/Jung_2026_alchemica-aic-commitment-lower-bound.pdf?download=1) |
| alchemica-aic-commitment-lower-bound-1.0.1.zip | 142,409 | `md5:f2688e9600d3338fd3cda7b01c45e937` | [Zenodo](https://zenodo.org/records/24985181/files/alchemica-aic-commitment-lower-bound-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `PROOF.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24985181](https://doi.org/10.5281/zenodo.24985181) |
| 1.0.0 | 2026-12-04 | [10.5281/zenodo.24792075](https://doi.org/10.5281/zenodo.24792075) |

## Cite

```bibtex
@misc{jung24792074,
  author = {Jung, Henry Chan},
  title = {Mark counting and Lyapunov drift for a leaky antithetic integral controller},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24985181}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
