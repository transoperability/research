# Recursive teaching in VC dimension two: the universal five-label bound, small-fiber exchange, and the open gap to three

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-21 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25482828](https://doi.org/10.5281/zenodo.25482828) · [All versions: 10.5281/zenodo.25325908](https://doi.org/10.5281/zenodo.25325908) · [Zenodo record](https://zenodo.org/records/25482828)

**Keywords:** recursive teaching dimension, VC dimension, teaching sets, projection fibers, parity obstruction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Every finite binary concept class C ⊆ {0, 1}^(X) of VC dimension at most one can be taught recursively using at most one label per concept. At VC dimension two, however, the recursive teaching dimension RTD (C) can exceed VCD (C): Warmuth’s ten-concept class on five coordinates attains VCD = 2 and RTD = 3. Prior to the results integrated here, the universal bound at VC dimension two lay in the interval [3, 6], established by Doliwa, Fan, Simon, and Zilles (2014) from below and by Chen, Cheng, and Tang (2016, Theorem 3) from above. We integrate three complementary components into one self-contained account: (i) a minimum-fiber coordinate-exchange lemma and the conditional size bound 5m + 4 for a hypothetical (3, 6)-class with TS_(min) ≥ 3; the resulting small-domain exclusion is a self-contained special-case proof of the arbitrary-domain bound of Kudriashov (2026); (ii) a hand-verifiable parity-collapse lemma on a triple whose three coordinate pairs are shattered and whose missing pattern is normalised to 000; and (iii) a direct, computer-free proof that every nonempty finite binary class C with VCD (C) ≤ 2 satisfies TS_(min)(C) ≤ 5 and therefore RTD (C) ≤ 5. Pure standard-library Python scripts (zero floating-point operations, zero assertion-dependent checks) independently replay the 24³ = 13,824 colourings of the parity obstruction, the explicit witnesses, the exhaustive three-coordinate (3, 6) check, and three negative controls that reject tampered inputs. The tight universal constant among {3, 4, 5} (frontier B05) and unrestricted exclusions at larger coordinate counts (frontier B04) remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_flag09-rtd-vc2-le5.pdf](Jung_2026_flag09-rtd-vc2-le5.pdf) | 124,532 | `d9df1766bcca419093cbd104f6f5a8bec80dbdb043d8e0d730c6b2597f2e0cf5` | [Zenodo](https://zenodo.org/records/25482828/files/Jung_2026_flag09-rtd-vc2-le5.pdf?download=1) |
| flag09-rtd-vc2-le5-reproduction-1.0.5.zip | 150,696 | `d0f103ca512c7dfa4af735dfeda2d3c428b40557a9704aaaff525423c3fbcb4c` | [Zenodo](https://zenodo.org/records/25482828/files/flag09-rtd-vc2-le5-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `control_no_side.py` (-ISB, -ISBO): `[((0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0)), ((0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 0,`
- `locus_16row_control.py` (-ISB, -ISBO): `A patterns all odd parity, 000 absent: True`
- `parity_exact_locus_audit.py` (-ISB, -ISBO): `exact-only=0 all-equal-subset-only=0`
- `parity_exact_structure.py` (-ISB, -ISBO): `per-pair colour-vector multiset: Counter({(0, 1, 2, 3): 3, (1, 0, 2, 3): 3, (2, 0, 1, 3): 3, (0, 1, 3, 2): 3, (1, 0, 3, `
- `triangle_parity.py` (-ISB, -ISBO): `[((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1))]`
- `verify_flag09_rtd.py` (-ISB, -ISBO): `FLAG09_VERIFY_OK witness_n3=(|C|=4,VCD=2,P3=4,TS=2,RTD=2) witness_warmuth=(|C|=10,VCD=2,P3=7,TS=3,RTD=3) exhaustive_n3_3`
- `verify_rtd_vc2_complement.py` (-ISB, -ISBO): `  parity_set_level=(surviving=24,violations=0,traces=1)`
- `verify_warmuth_subclasses.py` (-ISB, -ISBO): `WARMUTH_SUBCLASSES=PASS total=1023 hist=0:10,1:590,2:422,3:1 rtd=3 control_drop28=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-21 | [10.5281/zenodo.25482828](https://doi.org/10.5281/zenodo.25482828) |
| 1.0.4 | 2026-12-18 | [10.5281/zenodo.25376913](https://doi.org/10.5281/zenodo.25376913) |
| 1.0.2 | 2026-12-18 | [10.5281/zenodo.25340501](https://doi.org/10.5281/zenodo.25340501) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25325909](https://doi.org/10.5281/zenodo.25325909) |

## Cite

```bibtex
@misc{jung25325908,
  author = {Jung, Henry Chan},
  title = {Recursive teaching in VC dimension two: the universal five-label bound, small-fiber exchange, and the open gap to three},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25482828}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
