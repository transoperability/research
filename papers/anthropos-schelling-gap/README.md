# Vanishing investment costs in a two-neighbourhood Schelling game

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-24 · Preprint · 18 pages

[Version DOI: 10.5281/zenodo.25602389](https://doi.org/10.5281/zenodo.25602389) · [All versions: 10.5281/zenodo.24704421](https://doi.org/10.5281/zenodo.24704421) · [Zenodo record](https://zenodo.org/records/25602389) · [한국어](README_KO.md)

**Keywords:** Schelling bounded neighbourhood games, Nash equilibrium, tie-breaking, investment cost, utility floors, social welfare, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Gairing, Vetta and Zhao’s two-neighbourhood Schelling game in Figure 6 of Cities at Play, used in their Theorem 2, admits continuous piecewise-linear investments that give its unique Nash equilibrium any prescribed fraction 0 < ϵ ≤ 1 of the original welfare optimum 1/4 at arbitrarily small L¹ cost. A ramp of width δ at capacity gives welfare ϵ/4 and costs δϵ/8 by a triangle area calculation. Exact rational arithmetic checks the ramp values and cost at ϵ = 1/10 and δ = 10⁻⁶. Gairing, Vetta and Zhao obtain the same welfare with a plateau costing ϵ²/32. Comparing the vanishing-cost limit c → 0⁺ with zero investment c = 0 from the start shows that the welfare jump at c = 0 is governed by tie-breaking at zero-utility boundaries: on Figure 6, any positive ramp forces (1, 0) as the strict unique equilibrium with welfare ϵ/4, whereas at c = 0 stay-on-tie drops welfare to 0 and move-on-tie destroys pure equilibrium existence. On the minimal linear instance f₁(s) = 0, f₂(s) = s (opt = 1), tie-breaking at c = 0 flips worst-case equilibrium welfare from 0 (stay-on-tie) to 1 (move-on-tie), while any rudimentary floor max {s, δ} with 0 < δ ≤ 1, of cost δ²/2 → 0, restores (0, 1) uniquely under both rules. For a separate pair of neighbourhoods with prescribed utility peaks, the quadratic objective under sufficient floor constraints has minimum 5/8 in each floor ordering. On Figure 6, every L-Lipschitz nonnegative pair (L ≥ 1) securing ϵopt at every stay-on-tie equilibrium costs at least ϵ²opt/(8(L + 1)) (attained at δ = ϵ/(4(L + 1))), whereas every concave nonnegative g₁ (with g₂ = 0) costs at least (√(2)-1)εopt (attained uniquely by an affine replacement). The uniform rudimentary coefficient on general instances remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_anthropos-schelling-gap.pdf](Jung_2026_anthropos-schelling-gap.pdf) | 184,355 | `abe429924c37aa237e509b91fce0e658ba6e9480eaf17f015cbfad6aa6a01790` | [Zenodo](https://zenodo.org/records/25602389/files/Jung_2026_anthropos-schelling-gap.pdf?download=1) |
| anthropos-schelling-gap-reproduction-1.0.7.zip | 238,665 | `31f79dbdc8d06ba3fc4baa706db1c8d801661540298d54f1c9a9c772dfa5a4a0` | [Zenodo](https://zenodo.org/records/25602389/files/anthropos-schelling-gap-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Proof.lean`: `'C3.welfareAndCostCertificate_true' does not depend on any axioms`
- `replay_schelling_checks.py` (-IB, -IBO): `PASS`
- `verify_lipschitz_and_concave_fig6_20261215.py` (-IB, -IBO): `LIPSCHITZ_CONCAVE_FIG6_VERIFIED pairs=20 grid_checks=400 identity_points=209 witnesses=4 counterexamples=3`
- `verify_schelling_gap.py` (-IB, -IBO): `SCHELLING_GAP_PASS`
- `verify_schelling_gap_v2.py` (-IB, -IBO): `SCHELLING_GAP_PASS`
- `verify_schelling_gap_v3.py` (-IB, -IBO): `SCHELLING_GAP_PASS`
- `verify_schelling_gap_v4.py` (-IB, -IBO): `SCHELLING_GAP_PASS`
- `verify_vanishing_cost_tiebreak.py` (-IB, -IBO): `VANISHING_COST_TIEBREAK_PASS grid_points=1001 ramp_cases=3 floor_deltas=4 fig6_zero_stay=1 fig6_zero_move=0 ex3_zero_sta`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-24 | [10.5281/zenodo.25602389](https://doi.org/10.5281/zenodo.25602389) |
| 1.0.6 | 2026-12-23 | [10.5281/zenodo.25548778](https://doi.org/10.5281/zenodo.25548778) |
| 1.0.5 | 2026-12-16 | [10.5281/zenodo.25267923](https://doi.org/10.5281/zenodo.25267923) |

## Cite

```bibtex
@misc{jung24704421,
  author = {Jung, Henry Chan},
  title = {Vanishing investment costs in a two-neighbourhood Schelling game},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602389}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
