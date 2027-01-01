# The Universal Local Bridge-Excess Law and Indirect-Loading Veto on Regular Modules

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25403277](https://doi.org/10.5281/zenodo.25403277) · [All versions: 10.5281/zenodo.25403276](https://doi.org/10.5281/zenodo.25403276) · [Zenodo record](https://zenodo.org/records/25403277)

**Keywords:** coalition games, average-degree-equalized payoff, irregular bridge, multigraph, indirect veto, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answer. Connect any d-regular simple module D_(t) (t ≥ 2, d ≥ 0) to any loopless multigraph C_(k) (arbitrary topology and degree sequence) via any bipartite bridge multigraph B with bridge degrees b(v) ≥ 0 on v ∈ D_(t), and embed the resulting component isolated inside an N-vertex ambient graph G (N ≥ t + k). Defining the local bridge excess Δ(v):= ∑_(y ∈ N_(D_(t))(v))b(y) + ∑_(e = (v, u) ∈ E_(B)(v))(deg_(G)(u) − d) − (d + 1), every vertex v ∈ D_(t) obeys the exact, universal surplus identity u_v(V) - u_v(D_t) = (N + 1)(Δ(v))/(d + b(v) + 1) + (t + 1). Hence v strictly peels iff Δ(v) < 0, holds exact N-independent constant surplus t + 1 iff Δ(v) = 0, and strictly vetoes iff Δ(v) > 0. This single equation unifies five earlier families—complete joins, spanning (r, s)-biregular bridges, single-bridge cuts, twin-clique cliffs, and closed-neighborhood partial-matching laws—as one-line specializations. Remarkably, it also exposes indirect-loading veto: an interior vertex with zero direct bridge edges (b(v) = 0) crosses from peeling (Δ < 0) through constant surplus (Δ = 0) into strict veto (Δ > 0) whenever its internal neighbors carry total bridge load B_(int)(v) > d + 1 (explicit witness on K₄ linked to I₂). Method. Exact neighbor-degree decomposition against the grand coalition V(G) (|V(G)| = N). Verification. Pure Python standard-library verification (fractions.Fraction, zero floats, zero asserts) passes 330 exact checks across 10 irregular simple/multigraph bridges, an indirect-loading phase transition on K₄, all 63 nonzero bridge-degree profiles on K₃ → I₂, and all 4 family unifications, with zero dual-mode (-I -S -B vs. -I -B -O) discrepancy.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-local-bridge-excess-law-indirect-reproduction-1.0.0.zip |  | `d7b2112f99685867839cf7d789e0c65c6b894b0cbc3d48d2ea7151072719bc36` | [Zenodo](https://zenodo.org/records/25403277/files/universal-local-bridge-excess-law-indirect-reproduction-1.0.0.zip?download=1) |
| Jung_2026_universal-local-bridge-excess-law-indirect.pdf |  | `ddc1338d5e1551a1fd13138439e4147bd334950dc20761fb329365f2287904c7` | [Zenodo](https://zenodo.org/records/25403277/files/Jung_2026_universal-local-bridge-excess-law-indirect.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_universal_excess.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_universal_excess.py` (-ISB, -ISBO): `UNIVERSAL_EXCESS_CHECKS=330 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25403277](https://doi.org/10.5281/zenodo.25403277) |

## Cite

```bibtex
@misc{jung25403276,
  author = {Jung, Henry Chan},
  title = {The Universal Local Bridge-Excess Law and Indirect-Loading Veto on Regular Modules},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25403277}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
