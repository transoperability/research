# The Universal Multigraph Bridge-Excess Law and Unbridged Irregularity Immunity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25623290](https://doi.org/10.5281/zenodo.25623290) · [All versions: 10.5281/zenodo.25623289](https://doi.org/10.5281/zenodo.25623289) · [Zenodo record](https://zenodo.org/records/25623290)

**Keywords:** coalition games, average-degree-equalized payoff, irregular module, multigraph, bridge excess, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answer. Drop every regularity assumption. Let D_(t) (t ≥ 1) and C_(k) (k ≥ 1) be arbitrary loopless multigraphs linked by any bipartite bridge multigraph B with bridge degrees b(v) ≥ 0, embedded isolated inside an N-vertex graph G (N ≥ t + k). For each v ∈ D_(t) with internal degree d_(v) and internal neighbor-degree sum D_(v), define its internal reference degree q_(v):= (D_(v) + d_(v))/(d_(v) + 1) and local bridge excess Δ(v):= B_(int)(v) + ∑_(e = (v, u) ∈ E_(B)(v))(deg_(G)(u) − q_(v)) − (d_(v) + 1), where B_(int)(v) = ∑_(e = (v, y) ∈ E_(D_(t))(v))b(y). Then D_(v) cancels identically, yielding the exact surplus law u_v(V) - u_v(D_t) = (N + 1)(Δ(v))/(d_v + b(v) + 1) + (t + 1) = (N + 1)((v))/((d_v + 1)(d_v + b(v) + 1)) + (t + 1), where Γ(v) = (d_(v) + 1)Δ(v) ∈ ℤ is purely integer. Consequently, v peels iff Γ(v) < 0, holds exact constant surplus t + 1 iff Γ(v) = 0, and strictly vetoes iff Γ(v) > 0. Two striking consequences follow immediately: (i) for unbridged vertices (b(v) = 0), the external sum vanishes so q_(v) and D_(v) disappear completely—the phase depends solely on d_(v) and B_(int)(v) regardless of how irregular D_(t) is (e.g., any leaf of any star K_(1, m) crosses at b_(hub) = 2 for every m ≥ 2); and (ii) for d-regular D_(t), q_(v) = d identically, recovering the regular bridge-excess law symbol for symbol. Method. Exact cancellation of D_(v) via q_(v)(d_(v) + 1) = D_(v) + d_(v). Verification. Pure Python standard-library verification (fractions.Fraction, zero floats, zero asserts) passes 163 exact checks across 8 irregular simple/multigraph module pairs (including stars, paths, diamonds, paws, trees, and isolated vertices), 15 star-leaf immunity checks (m ∈ {2, …, 6}), and the K₄ regular recovery, with zero dual-mode (-I -S -B vs. -I -B -O) discrepancy.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_universal-multigraph-bridge-excess-law-unbridged.pdf](Jung_2026_universal-multigraph-bridge-excess-law-unbridged.pdf) | 100,906 | `dc0d1864e32451d788d5b27a711217863f2a69fab2dd786a89e7a5f1eab2fa33` | [Zenodo](https://zenodo.org/records/25623290/files/Jung_2026_universal-multigraph-bridge-excess-law-unbridged.pdf?download=1) |
| universal-multigraph-bridge-excess-law-unbridged-reproduction-1.0.0.zip | 106,720 | `f5c026fdfe19e65280fabb942e4f609640d25432530fdbafd5486334e18d136f` | [Zenodo](https://zenodo.org/records/25623290/files/universal-multigraph-bridge-excess-law-unbridged-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_irregular_excess.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_irregular_excess.py` (-ISB, -ISBO): `IRREGULAR_EXCESS_CHECKS=163 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623290](https://doi.org/10.5281/zenodo.25623290) |

## Cite

```bibtex
@misc{jung25623289,
  author = {Jung, Henry Chan},
  title = {The Universal Multigraph Bridge-Excess Law and Unbridged Irregularity Immunity},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25623290}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
