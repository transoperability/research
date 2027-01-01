# Refutation of the v3<=15 Barrier: First v3>=16 Witnesses at t=40

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25416528](https://doi.org/10.5281/zenodo.25416528) · [All versions: 10.5281/zenodo.25416527](https://doi.org/10.5281/zenodo.25416527) · [Zenodo record](https://zenodo.org/records/25416528)

**Keywords:** 3-adic valuation, quintic perturbation, Granville-Lucas, Hensel lifting, Luce mixtures, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Advancing the odd-cycle Luce-mixture Laurent tower beyond t = 27 at precision 3¹⁶ = 43,046,721 refutes the conjectural uniform bound v₃(y_(3m + 1)) ≤ 15 simultaneously on both surviving excess-5 branches. Using checkpointed unit-factorial Granville–Lucas evaluation with the full mod-3¹⁶ quintic perturbation law, we locate the first v₃ ≥ 16 witnesses at the repunit index t = 40 = (1111)₃: on the d₃ = 1 branch (q^(′) = 81t + 46), q^(′) = 3,286 (k = 7,186,849) satisfies y_(7,186,849) ≡ 0 (mod 43,046,721); on the d₃ = 2, s = 9t + 5 sub-branch (q^(′) = 243t + 154), q^(′) = 9,874 (k = 21,594,805) satisfies y_(21,594,805) ≡ 0 (mod 43,046,721). Both witnesses occur while the quintic contribution t₅(k) ≡ 0 (mod 3) vanishes identically. In addition, we explain the algebraic origin of the residue-class omissions of Q₃(σ)⁵ (mod 3) modulo 9 via the Frobenius factorization Q₃⁵ = Q₃³Q₃² in 𝔽₃[σ] and classify the exact omission sets of Q₃^(p) (mod 3) modulo 9 for all 1 ≤ p ≤ 9 (showing p = 3, 6 omit all classes outside {0, 3, 6} and p = 9 collapses strictly to {0}). All 20/20 checks are reproduced by a standalone read-only exact-arithmetic verifier with 3/3 adversarial mutations rejected.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_refutation-v3-15-barrier-first-v3.pdf |  | `570127ed2dabab58532fb28509f41766a69ec6899fcdad800483b7f1105d940c` | [Zenodo](https://zenodo.org/records/25416528/files/Jung_2026_refutation-v3-15-barrier-first-v3.pdf?download=1) |
| refutation-v3-15-barrier-first-v3-reproduction-1.0.0.zip |  | `f7e89aacdced374997039f733f99f57d8d9fd8cfa51742c650aa6680299411ee` | [Zenodo](https://zenodo.org/records/25416528/files/refutation-v3-15-barrier-first-v3-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod43046721_break16.py` (-ISB, -ISBO): `TOTAL: 20/20 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25416528](https://doi.org/10.5281/zenodo.25416528) |

## Cite

```bibtex
@misc{jung25416527,
  author = {Jung, Henry Chan},
  title = {Refutation of the v3<=15 Barrier: First v3>=16 Witnesses at t=40},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25416528}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
