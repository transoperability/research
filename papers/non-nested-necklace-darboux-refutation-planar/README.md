# Non-Nested Linear Necklace Darboux Refutation and Planar Flip Proof for Pairs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-02 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25873270](https://doi.org/10.5281/zenodo.25873270) · [All versions: 10.5281/zenodo.25820331](https://doi.org/10.5281/zenodo.25820331) · [Zenodo record](https://zenodo.org/records/25873270)

**Keywords:** necklace splitting, EF1 fairness, discrete Darboux property, non-crossing matchings, dual-tree flip, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Alon, Grabarz, Grytczuk, and Więcławska (arXiv:2612.09956v1), we study non-nested discrete Darboux properties of one-colored (k = 1) valued necklaces and prove circular m = 2 Darboux for non-crossing matchings across all numbers of thieves t ≥ 1. First, for all t ≥ 3 and m ≥ 4, the explicit {0, 1, m − 1} necklace W_(t, m) refutes discrete Darboux for all non-nested 2(t − 1)-cut linear partitions, with a closed-form run-counting pigeonhole proof (). The linear argument does not transfer to circular cuts (the L-witness uses 2t − 1); for t = 3, m = 4, 5, 6 exhaustive enumeration gives L^(circ) = H^(circ) = m − 1, so there the same necklace does not refute the circular family. Second, at t = 3, m = 3, both non-nested 4-cut linear partitions (𝒫₃^(lin, 4)) and 5-cut circular partitions (𝒫₃^(circ, 5)) exhibit explicit Darboux gaps (), while at m = 4 an explicit 12-bead instance of 𝒫₃^(circ, 5) leaves the gap (10, 11). Third, for every t ≥ 1, every C ∈ ℝ_(≥ 0)^(2t), and every q ∈ [L_(t)^(circ)(C), H_(t)^(circ)(C)] (q ≥ 0), a planar dual-tree chord flip proves circular discrete Darboux for non-crossing matchings at m = 2 (); conditional on the Universal Shift Lemma and Good-Index Existence from an unpublished companion manuscript (in preparation), this yields fair EF1 t-splittings of open 2t-bead necklaces with at most 2(t − 1) linear cuts. We credit, which claims the full k = 1, all t ≥ 2, 2(t − 1)-cut result (with a claimed Lean 4 proof). Finally, on W_(3, 4), allowing 5 linear cuts produces 12 gap-hitting partitions and 10 single-bead mutations collapse the 4-cut gap (Proposition). No stronger linear non-nested refutation or exact-integer dual-tree flip verification for this scope was found in a limited search.

Open question. Does some necklace refute circular 2(t − 1)-cut discrete Darboux for t ≥ 3, m ≥ 4, or does circular Darboux hold?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_non-nested-necklace-darboux-refutation-planar.pdf](Jung_2026_non-nested-necklace-darboux-refutation-planar.pdf) | 140,886 | `2a54b6f486e3a78745e49a7cf0b0cec50d6ce0b7006f49c7040f5b7136499b22` | [Zenodo](https://zenodo.org/records/25873270/files/Jung_2026_non-nested-necklace-darboux-refutation-planar.pdf?download=1) |
| non-nested-necklace-darboux-refutation-planar-reproduction-1.0.2.zip | 155,525 | `152d5dd512d5b050ece60d03b1506ccf5b89658331afe9e70c9f7f1ec2808a02` | [Zenodo](https://zenodo.org/records/25873270/files/non-nested-necklace-darboux-refutation-planar-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_necklace_darboux_m2.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_necklace_darboux_m2.py` (-ISB, -ISBO): `T4_W34_MUTANT_COLLAPSES=10`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-02 | [10.5281/zenodo.25873270](https://doi.org/10.5281/zenodo.25873270) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820332](https://doi.org/10.5281/zenodo.25820332) |

## Cite

```bibtex
@misc{jung25820331,
  author = {Jung, Henry Chan},
  title = {Non-Nested Linear Necklace Darboux Refutation and Planar Flip Proof for Pairs},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25873270}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
