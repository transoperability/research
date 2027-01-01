# No projective 9-divisible ternary code of length 77, and dimension at least 10 for projective 16-divisible binary codes of length 130

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-09 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25004976](https://doi.org/10.5281/zenodo.25004976) · [All versions: 10.5281/zenodo.25004975](https://doi.org/10.5281/zenodo.25004975) · [Zenodo record](https://zenodo.org/records/25004976) · [한국어](README_KO.md)

**Keywords:** divisible codes, projective codes, MacWilliams identities, Pless power moments, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Sascha Kurz's survey Divisible Codes (arXiv:2112.11763, version 5) determines the lengths of projective 9-divisible ternary linear codes except for ten values, among them 77 (Lemma 7.9), and asks whether a projective 16-divisible binary linear code of length 130 exists (Research problem after Lemma 7.4). We prove that no projective 9-divisible [77,k]_3 code exists for any k≥ 1, and that a projective 16-divisible binary code of length 130, if it exists, has dimension k≥ 10. Both proofs add the Pless power moments with fixed rational weights. At length 77 two such combinations leave only k=9, where the first of them and a third combination put the number A_9 of weight-9 words in [42/145, 6/5], although A_9 is even. The arithmetic, from the moment equations to the contradiction, is checked by the Lean 4 kernel, by a route at k=9 that does not use the third combination. At length 130 one combination takes values divisible by 2^9 at every admissible weight, which forces 2^9| 35· 2^(k-1); the Lean kernel checks this final arithmetic implication, and an exact scan at k=9 reproduces the obstruction. The abstract of the Zenodo record Two Excluded Lengths of Projective Divisible Codes states the exclusion of 77, so our ternary result is a further proof of that statement. Length 130 with k≥ 10 and ternary length 70 stay open.Open question. Open question 1: does a projective 16-divisible binary code of length 130 exist? By Proposition 3 any such code has $k\ge 10$; for those dimensions the $v_1$ identity asks only for $S=35\cdot 2^{k-10}-10\ge 0$, so the obstruction used here is gone and a nonexistence proof needs a further idea. Open question 2: with 77 removed, 70 is the smallest length left in [K, Lemma 7.9] — does a projective 9-divisible ternary code of length 70 exist? First challenge: binary length 130 at $k=10$ ($S=25$): a new obstruction beyond the parity of $A_9$ and the power of 2 in the $v_1$ identity Start from: verification/KurzV01N77AllK.lean, verification/BinaryLength130.lean

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_kurz-projective-divisible-77-130.pdf](Jung_2026_kurz-projective-divisible-77-130.pdf) | 103,812 | `md5:a879c0d4ff187cef4cae9cfafeb5e651` | [Zenodo](https://zenodo.org/records/25004976/files/Jung_2026_kurz-projective-divisible-77-130.pdf?download=1) |
| kurz-projective-divisible-77-130-1.0.0.zip | 129,796 | `md5:9be66c8405fc63d8bf1697e69e33fc10` | [Zenodo](https://zenodo.org/records/25004976/files/kurz-projective-divisible-77-130-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean-toolchain`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-09 | [10.5281/zenodo.25004976](https://doi.org/10.5281/zenodo.25004976) |

## Cite

```bibtex
@misc{jung25004975,
  author = {Jung, Henry Chan},
  title = {No projective 9-divisible ternary code of length 77, and dimension at least 10 for projective 16-divisible binary codes of length 130},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25004976}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
