# Four-Hub Clusters (K4 and K4-e) under Average Equal Treatment: Clique Thresholds and Tip–Spine Asymmetry

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25469072](https://doi.org/10.5281/zenodo.25469072) · [All versions: 10.5281/zenodo.25469071](https://doi.org/10.5281/zenodo.25469071) · [Zenodo record](https://zenodo.org/records/25469072)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, hedonic games, strict core, average equal treatment, four-hub clusters

## Abstract

Extending the strict-core classification under Average Equal Treatment (avg-EQ) from three-hub triangles (K₃) and C₄-joined pairs to four-hub dense clusters, we establish exact closed-form payoffs and stability thresholds for complete four-hub cliques (K₄) and hub-diamonds (D₄ = K₄ {w₀w₃}) when each hub w_(k) carries p_(k) ≥ 1 external branches. For the merged cluster M_(K₄) = N_(G)[{w₀, w₁, w₂, w₃}] of order p₀ + p₁ + p₂ + p₃ + 4, every external neighbor x satisfies u_(x)(M_(K₄)) > (3N − 1)/2 unconditionally for all p_(k) ≥ 1, eliminating P₃-peeling; instead, the symmetric K₄ cluster (p, p, p, p) exhibits a sharp clique-blocking threshold u_(w_(k))(M_(K₄)) ≥ 3N ⇔ N ≥ 2p + 7, so that at (1, 1, 1, 1), N = 8, K₄ strictly blocks M_(K₄) and isolating K₄ yields a strict core, whereas N = 9 ties at 27 = 3N and N ≥ 10 stabilizes M_(K₄) strictly. In a hub-diamond D₄, spine hubs (w₁, w₂, internal degree 3) are unconditionally immune to P₃-peeling, whereas tip hubs (w₀, w₃, internal degree 2) obey the sharp threshold p₀N > p₀ + 2(p₁ + p₂ + p₃) + 2, which reduces at p₀ = 1 (d_(G)(w₀) = 3) to N > 2(p₁ + p₂ + p₃) + 3 (failing at (1, 2, 1, 1), N = 11 and (1, 2, 2, 2), N = 13, and simultaneously on both tips at (1, 3, 2, 1), N = 15). Peeling one failing P₃ branch from M_(D₄) restores strict-core stability and even rescues the opposite failing tip at (1, 3, 2, 1), whereas isolating D₄ alone fails via leaf absorption despite dominating every star K_(1, p₀ + 2). Exact rational verification using pure integer and fractions.Fraction arithmetic (DIFF=0 across python3 -I -B and -I -O) confirms 15 exhaustive connected instances, 2,560 algebraic inequalities, and 5/5 negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| four-hub-clusters-k4-k4-e-reproduction-1.0.0.zip | 93,869 | `7965e28bcbdb8294ff46dfc37ecf562d723957ff5530cd1e76eee95bdab2189a` | [Zenodo](https://zenodo.org/records/25469072/files/four-hub-clusters-k4-k4-e-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_four-hub-clusters-k4-k4-e.pdf](Jung_2026_four-hub-clusters-k4-k4-e.pdf) | 87,891 | `9898bf987c009e5c9e2968fe8d33290873bcc63e0bc1abd9c6e2e75797706394` | [Zenodo](https://zenodo.org/records/25469072/files/Jung_2026_four-hub-clusters-k4-k4-e.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_k4_d4_hub_avg_eq.py` (-ISB, -ISBO): `K4_D4_HUB_AVG_EQ_PASS exhaustive=15 alg_checks=2560 negative_controls=5/5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469072](https://doi.org/10.5281/zenodo.25469072) |

## Cite

```bibtex
@misc{jung25469071,
  author = {Jung, Henry Chan},
  title = {Four-Hub Clusters (K4 and K4-e) under Average Equal Treatment: Clique Thresholds and Tip–Spine Asymmetry},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469072}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
