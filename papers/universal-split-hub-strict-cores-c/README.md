# The C4-Petal Obstruction and Counterexamples for Sparse-Hub Average Equal Treatment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25850604](https://doi.org/10.5281/zenodo.25850604) · [All versions: 10.5281/zenodo.25469050](https://doi.org/10.5281/zenodo.25469050) · [Zenodo record](https://zenodo.org/records/25850604)

**Keywords:** hedonic games, strict core, average equal treatment, sparse-hub networks, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We correct and tighten our prior study of strict cores for Average Equal Treatment (avg-EQ) hedonic games on sparse-hub networks G = (V, E) whose hubs W = {w ∈ V: d_(G)(w) ≥ 3} ≠ ∅ satisfy dist_(G)(w, w^(′)) ≥ 3 for all distinct w, w^(′) ∈ W. First, we retract the universal sufficiency claim of Theorem 3 in version 1.0.0 and exhibit three verified rational counterexamples: a 17-vertex tree blocked under a (5, 6) residual-path cut, a 22-vertex three-leg network with an unavoidable 10-vertex blocker that defeats every choice of residual-path cut, and the generalized theta graph Θ(6, 6, 31) (N = 42) blocked under an adverse (3, 5⁵) cut. Second, we record the exact components that remain valid: (i) the connected-coalition reduction for strict-core stability, (ii) exact closed-form payoffs for star hubs and one-triangle hubs, and (iii) the C₄-petal obstruction and uniqueness proposition showing that any degree-3 hub on a 4-cycle lies on at most one 4-cycle, whose apex has degree 2 and which weakly blocks the split-hub partition via an exact 2N − 1 tie on the two hub neighbors. Third, we fix the prescribed canonical path cut (r = 5q + j, q ≥ 1) and state an open conjecture for generalized theta graphs. Pure integer and fractions.Fraction verification confirms all 17 exhaustive connected instances under both path-cut orientations, G₁₇ under both canonical orientations, all 8 residual-P₂ cuts on G₂₂, 3 C₄-petal repairs, all 3 counterexamples, 2,690 algebraic inequalities, 12 one-triangle payoff identities, and 14 canonical path-cut cases with identical output across python3 -I -S -B and python3 -I -B -O.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-split-hub-strict-cores-c-reproduction-1.0.3.zip | 126,467 | `85d4abf6c4df6a445689dafa7ea58837d8bd7612a5006b527a8a3c5fadf2cac3` | [Zenodo](https://zenodo.org/records/25850604/files/universal-split-hub-strict-cores-c-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_universal-split-hub-strict-cores-c.pdf](Jung_2026_universal-split-hub-strict-cores-c.pdf) | 110,458 | `970417c8b58fc4cdc7569391ce06f0c9321fdd3a80f7ed764138b1d8f0c70db0` | [Zenodo](https://zenodo.org/records/25850604/files/Jung_2026_universal-split-hub-strict-cores-c.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `run_IB.txt`, `run_IO.txt`, `verify_sparse_hub_avg_eq.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_sparse_hub_avg_eq.py` (-ISB, -ISBO): `VERIFIED_ALL: exhaustive=17, c4_repair_checks=3, counterexamples=3, alg_checks=2690, triangle_checks=12, barbell_p5_bloc`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25850604](https://doi.org/10.5281/zenodo.25850604) |
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25828465](https://doi.org/10.5281/zenodo.25828465) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469051](https://doi.org/10.5281/zenodo.25469051) |

## Cite

```bibtex
@misc{jung25469050,
  author = {Jung, Henry Chan},
  title = {The C4-Petal Obstruction and Counterexamples for Sparse-Hub Average Equal Treatment},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25850604}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
