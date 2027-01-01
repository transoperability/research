# The unit-sign criterion in Zauner's Galois reduction through dimension 1000

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-23 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25548441](https://doi.org/10.5281/zenodo.25548441) · [All versions: 10.5281/zenodo.25288632](https://doi.org/10.5281/zenodo.25288632) · [Zenodo record](https://zenodo.org/records/25548441) · [한국어](README_KO.md)

**Keywords:** ray class fields, real quadratic units, Zauner's conjecture, cubic residues, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Does Hassan Khodaiemehr’s real-place unit-sign criterion (C_(d)) hold beyond his generation family, what governs the two even-index branches d = t² − 1 and d = t² + 3, and when is the unit index r = [𝒪_(F)^(×): ⟨−1, ε_(α)⟩] odd? We answer all three questions and settle (C_(d)) unconditionally across both all d ≡ 1, 2 (mod 4) and the entire d = t² + 3 branch. First, an exact, division-free integer program confirms (C_(d)) across all 997 dimensions 4 ≤ d ≤ 1,000 by tracking a single signed cycle of powers of the fundamental unit η₀ modulo d^(′)𝒪_(F) with exponent parity, reproducing part of Khodaiemehr’s Table 6 (4 ≤ d ≤ 20,000) and twelve explicit unit-index records. Second, we prove unconditionally for every t ≥ 3 on d = t² − 1 that x ∈ R_(t)^(×) has order 6 (odd d) or 12 (even d) and omits −1, and we prove the exact counterpart for every t ≥ 1 on the second even-index branch d = t² + 3: the residue class y of β=(t+√(t^2+4))/2 in S_(t) = (ℤ/d^(′)ℤ)[Y]/(Y² − tY − 1) has order 6 (odd d) or 12 (even d), omits −1, and embeds injectively into 𝒪_(F)/d^(′)𝒪_(F) because gcd (c_(ω), d^(′)) = 1; since N(β) = −1 forces v₂(r) = 1, (C_(d)) holds unconditionally for all d = t² + 3. Third, we prove that r is even if and only if d = t² − 1 or d = t² + 3, which excludes even r throughout Khodaiemehr’s prime-power family 𝒫 and throughout all d ≡ 1, 2 (mod 4), proving (C_(d)) unconditionally for every d ≡ 1, 2 (mod 4) (removing the m² − 1 squarefree assumption of Theorem VI.38 for (C_(d))). Restriction of real-place inertia to the squared-overlap field M_(ε) in Theorem VI.46 remains open in general.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| physica-zauner-cond-cd-reproduction-1.0.5.zip | 148,031 | `8f4583ddac2c1ba64a26fccfcde9e6f3fe70915d503a0478cdd129f4ab878b69` | [Zenodo](https://zenodo.org/records/25548441/files/physica-zauner-cond-cd-reproduction-1.0.5.zip?download=1) |
| [Jung_2026_physica-zauner-cond-cd.pdf](Jung_2026_physica-zauner-cond-cd.pdf) | 133,076 | `8f954169aead8fa88176efa37302c68cfd937213f7842568b0232e053129593b` | [Zenodo](https://zenodo.org/records/25548441/files/Jung_2026_physica-zauner-cond-cd.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_zauner_cd_20261215.py` (-ISB, -ISBO): `ZAUNER_CD_PASS d_cycles=997 samples=12 t2m1=78 large_t=4 t2p3=80 large_t3=4 p_family_odd_r=98 mod4_12_odd_r=498 t2p3_v2_`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-23 | [10.5281/zenodo.25548441](https://doi.org/10.5281/zenodo.25548441) |
| 1.0.4 | 2026-12-16 | [10.5281/zenodo.25288633](https://doi.org/10.5281/zenodo.25288633) |

## Cite

```bibtex
@misc{jung25288632,
  author = {Jung, Henry Chan},
  title = {The unit-sign criterion in Zauner's Galois reduction through dimension 1000},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25548441}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
