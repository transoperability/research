# Cyclotomic case counts, aperiodic complement exclusions and Vuza spectra

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25236239](https://doi.org/10.5281/zenodo.25236239) · [All versions: 10.5281/zenodo.24731117](https://doi.org/10.5281/zenodo.24731117) · [Zenodo record](https://zenodo.org/records/25236239)

**Keywords:** cyclic tilings, Coven--Meyerowitz conditions, Vuza canons, Fuglede conjecture, DRAT, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We verify the known Coven–Meyerowitz condition (T2) at orders 120 and 180 by a finite decomposition. We certify the absence of aperiodic complements for three rhythms and verify six explicit spectra.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| cyclic-tilings-vuza-spectra-reproduction-1.0.2.zip | 7,780,777 | `78429a6da6214627176cbd652ab61ff506a0ec2cd8801ffeac725a553361addf` | [Zenodo](https://zenodo.org/records/25236239/files/cyclic-tilings-vuza-spectra-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_cyclic-tilings-vuza-spectra.pdf](Jung_2026_cyclic-tilings-vuza-spectra.pdf) | 120,068 | `d08bdd7d942c6134eb282bf8eb5e67eba79cc559f4a15db7a29ef2a476551704` | [Zenodo](https://zenodo.org/records/25236239/files/Jung_2026_cyclic-tilings-vuza-spectra.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CovenMeyerowitzSoundness.lean`: `'MusicaVuza.exact_three_prime_counts' does not depend on any axioms`
- `verify_boundary_cyclotomic_vs_aperiodic.py` (-ISB, -ISBO): `BOUNDARY_CYCLOTOMIC_VS_APERIODIC_PASS n6_t1_t2=True n6_per_only=1 n6_aper=0 n180_arith_excl=2/2 table1_t1t2=(1050:TT,231`
- `verify_musica_vuza.py` (-ISB, -ISBO): `MUSICA VUZA T2 FUGLEDE VERIFIED: z120_z180_drat=54/54 lean_obstructions=2/2 table1_drat=3/3 vuza_spectral=6/6 positive_c`
- `verify_musica_vuza_v2.py` (-ISB, -ISBO): `MUSICA VUZA T2 FUGLEDE VERIFIED: z120_z180_drat=54/54 lean_obstructions=2/2 table1_drat=3/3 vuza_spectral=6/6 positive_c`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25236239](https://doi.org/10.5281/zenodo.25236239) |

## Cite

```bibtex
@misc{jung24731117,
  author = {Jung, Henry Chan},
  title = {Cyclotomic case counts, aperiodic complement exclusions and Vuza spectra},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25236239}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
