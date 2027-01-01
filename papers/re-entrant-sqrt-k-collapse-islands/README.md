# Re-Entrant sqrt(k) Collapse Islands and Unconditional Local-Star Immunity in Star-Apex Wheel Clusters under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25466069](https://doi.org/10.5281/zenodo.25466069) · [All versions: 10.5281/zenodo.25466068](https://doi.org/10.5281/zenodo.25466068) · [Zenodo record](https://zenodo.org/records/25466069)

**Keywords:** avg-EQ, star-apex wheel, degree heterogeneity, local-star stability, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

In regular-apex wheel clusters R_(k, d) + C_(r), the naked-core collapse regime under the average-neighborhood egalitarian (avg-EQ) hedonic game always forms a single contiguous interval of rim lengths r ≥ 3 bounded above by r^(*)(k, d). Replacing R_(k, d) by a star apex backbone K_(1, k − 1) (S_(k, r) = K_(1, k − 1) + C_(r), k ≥ 3, r = m − k ≥ 3) breaks that contiguity at k = 8: at k = 8, r = 3 (N = 22), the degree-(m − 1) hub apex a^(*) vetoes naked-core collapse (+20 > 0), yet at k = 8, r = 4 (N = 24) collapse re-emerges (−122 < 0) before vanishing again at r ≥ 16. Theorem 1 derives exact closed-form payoff-gap identities for all three core classes (hub apex a^(*), leaf apex a_(leaf), and rim v) at general branch order N = (ℓ + 1)m. Because the −kr cross-term cancels identically in a^(*)’s numerator k² − k + r² − r + 2, the minimal-order (N = 2m) cubic leading term factors as (1 + c)(c − 1)²k³ with a double root at r = k, splitting the collapse band for every k ≥ 8 into a re-entrant √(k)-width collapse island r = k ± √(5k) + O(1) while leaf apexes retain the upper threshold r/k → 2. Theorem 2 proves that heavy-rim local-star immunity is invariant to any apex graph H_(k), and proves unconditional local-star immunity for both heavy hub apexes (slope 0, constant gap m(m − 1) ≥ 30) and heavy leaf apexes (slope (k − 2)(r − 1) ≥ 2). All identities (8,550 grid checks), 6 exhaustive connected-coalition SC(G) checks, and 2 negative controls are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_re-entrant-sqrt-k-collapse-islands.pdf |  | `20a6ef9657f51c7e3013b4c44876d9473f495333693c5801b74a7e1aed6541e4` | [Zenodo](https://zenodo.org/records/25466069/files/Jung_2026_re-entrant-sqrt-k-collapse-islands.pdf?download=1) |
| re-entrant-sqrt-k-collapse-islands-reproduction-1.0.0.zip |  | `75fa28854d7c9f6fed0770641d0444366697f7a00798147814a1791228ddf8ce` | [Zenodo](https://zenodo.org/records/25466069/files/re-entrant-sqrt-k-collapse-islands-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_star_apex_wheel_avg_eq.py` (-ISB, -ISBO): `GRID_CHECKS=8550 INSTANCE_CHECKS=6 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466069](https://doi.org/10.5281/zenodo.25466069) |

## Cite

```bibtex
@misc{jung25466068,
  author = {Jung, Henry Chan},
  title = {Re-Entrant sqrt(k) Collapse Islands and Unconditional Local-Star Immunity in Star-Apex Wheel Clusters under avg-EQ},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466069}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
