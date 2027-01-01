# The Universal Multigraph Bridge-Excess Law and Unbridged Irregularity Immunity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25673592](https://doi.org/10.5281/zenodo.25673592) · [All versions: 10.5281/zenodo.25623289](https://doi.org/10.5281/zenodo.25623289) · [Zenodo record](https://zenodo.org/records/25673592)

**Keywords:** coalition games, average-degree-equalized payoff, irregular module, multigraph, bridge excess, intermediate coalition, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Drop every regularity assumption. Let D_(t) (t ≥ 1) and C_(k) (k ≥ 1) be arbitrary loopless multigraphs linked by any bipartite bridge multigraph B with bridge degrees b(v) ≥ 0, together with N − t − k further vertices not adjacent to D_(t) ∪ C_(k) (N ≥ t + k). For each v ∈ D_(t) with internal degree d_(v) and internal neighbor-degree sum D_(v), define its internal reference degree q_(v):= (D_(v) + d_(v))/(d_(v) + 1) and local bridge excess Δ(v):= B_(int)(v) + ∑_(e = (v, u) ∈ E_(B)(v))(deg_(G)(u) − q_(v)) − (d_(v) + 1), where B_(int)(v) = ∑_(e = (v, y) ∈ E_(D_(t))(v))b(y). The internal part of D_(v) cancels identically; D_(v) survives only inside q_(v) in the external sum, and disappears completely when b(v) = 0. This yields the exact surplus law u_v(V) - u_v(D_t) = (N + 1)(Δ(v))/(d_v + b(v) + 1) + (t + 1) = (N + 1)((v))/((d_v + 1)(d_v + b(v) + 1)) + (t + 1), where Γ(v) = (d_(v) + 1)Δ(v) ∈ ℤ is purely integer. Consequently, v holds exact constant surplus t + 1 for all N ≥ t + k iff Γ(v) = 0 and strictly vetoes (surplus > t + 1 > 0) for all N ≥ t + k iff Γ(v) > 0; if Γ(v) < 0, the surplus is negative exactly when (N + 1)|Γ(v)|/((d_(v) + 1)(d_(v) + b(v) + 1)) > t + 1, so peeling is a large-N phase with an explicit threshold. The same algebraic substitution extends directly to any intermediate coalition D_(t) ⊆ S ⊆ V, adding the outside term N − |S| and replacing external degrees with degrees inside S; we also give the exact one-step increment formula and an explicit D₄-to-C₃ example where joining order flips the sign of Δ_(S)(v) twice (−3 → +1/3 → −1/3 → +2/3). Two consequences follow immediately: (i) for unbridged vertices (b(v) = 0), the external sum vanishes so q_(v) and D_(v) disappear completely—the phase depends solely on d_(v) and B_(int)(v) regardless of how irregular D_(t) is (e.g., any leaf of any star K_(1, m) crosses at b_(hub) = 2 for every m ≥ 2); and (ii) for d-regular D_(t), q_(v) = d identically, recovering the regular bridge-excess law symbol for symbol. Method. Exact cancellation of the internal D_(v) contribution via q_(v)(d_(v) + 1) = D_(v) + d_(v). Verification. Pure Python standard-library verification (fractions.Fraction, zero floats, zero asserts) passes 294 exact checks across 8 irregular simple/multigraph module pairs (grand and 118 intermediate-coalition checks), 15 star-leaf configurations (30 assertions, m ∈ {2, …, 6}), a finite-N crossing test on K_(1, 9), a bridged D_(v) survival check, the K₄ regular recovery, and 10 joining-order sign-flip checks, with dual-mode byte-identical output, a built-in --negative control (exit 1), and strict CLI rejection (exit 2).

Open question. If self-loops are permitted inside D_(t) or C_(k), how does the reference degree q_(v) and internal cancellation change?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-multigraph-bridge-excess-law-unbridged.pdf |  | `83ae016f9397e72d095e3d294cc827283110325da5f4b9806d6dea7c41296c60` | [Zenodo](https://zenodo.org/records/25673592/files/Jung_2026_universal-multigraph-bridge-excess-law-unbridged.pdf?download=1) |
| universal-multigraph-bridge-excess-law-unbridged-reproduction-1.0.2.zip |  | `b69c5e3b58bf7969346aff6d4579c2a27321a3d2e331776dae7d52b4d630d4ac` | [Zenodo](https://zenodo.org/records/25673592/files/universal-multigraph-bridge-excess-law-unbridged-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_irregular_excess.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_irregular_excess.py` (-ISB, -ISBO): `IRREGULAR_EXCESS_CHECKS=294 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673592](https://doi.org/10.5281/zenodo.25673592) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25658503](https://doi.org/10.5281/zenodo.25658503) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623290](https://doi.org/10.5281/zenodo.25623290) |

## Cite

```bibtex
@misc{jung25623289,
  author = {Jung, Henry Chan},
  title = {The Universal Multigraph Bridge-Excess Law and Unbridged Irregularity Immunity},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25673592}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
