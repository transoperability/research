# Universal two-replica sign cancellation in qubit stabilizer states and the finite-case closure of [[4,2,2]] distillation uniqueness

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2027-01-01 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25845676](https://doi.org/10.5281/zenodo.25845676) · [All versions: 10.5281/zenodo.25326383](https://doi.org/10.5281/zenodo.25326383) · [Zenodo record](https://zenodo.org/records/25845676)

**Keywords:** stabilizer codes, quantum error correction, magic-state distillation, two-replica sign cancellation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We present two exact results on finite Pauli stabilizer structures. First, for the n = 2 replica factorization in qubit stabilizer states (conjectured by Akella, Iizuka, and Miyata, arXiv:2607.06050v2; studied by Akella, Gadde, and Pandey, arXiv:2601.16258v1, and Camargo, Iizuka, and Nishida, arXiv:2612.15680v1; proved in general Coxeter form by Newton, Zenodo 25167514, 13 December 2026, following the binary repository note cited therein), the cancellation survives noncommuting factors. In Remark, XZX = −Z occurs twice, so the two negative signs cancel. What matters is that every ordered replica be Hermitian, with the prescribed support rule and top factor +I. Formally, for every fixed ordered gluing of Hermitian signed Pauli factors with h_([m]) = +I obeying the support rule, if every ordered replica g(r) is Hermitian then ∏_(r ∈ 𝔽₂^(m))ϵ(g(r)) = +1 identically—pairwise commutativity is sufficient, not necessary, and the genuine sharp boundary is admitting h_([m]) = −I. Our uniqueness statement concerns the distillation functional on pure codes. Equivalence of the four-qubit code under local Clifford operations and swaps is a separate classification. Specifically, we close the thirteen finite pure stabilizer parameter sets ([ [13, 3, d] ] and [ [n, 2, d] ] for 6 ≤ n ≤ 17) remaining in the distillation-functional uniqueness program for [ [4, 2, 2] ] over pure (d ≥ 2, d_(⟂) ≥ 2) stabilizer codes. Using the quantum MacWilliams dual at its fixed point x = 1/3, we establish the unconditional symmetric bound |kμ_(C)D| ≤ (n − 8)D + 8 for every pure stabilizer code satisfying (n − 8)D + 8 ≥ 0 (covering both n ≥ 8 and [ [7, 2, d] ], removing any positivity hypothesis on kμ_(C)D), then apply the quasiconvex endpoint bound g₈(n, D) = ((n − 8)D + 8)⁴/D³, a discrete Jensen lower bound for [ [7, 2, d] ], and an exact linear lower envelope for [ [6, 2, d] ]. All results are backed by pure standard-library exact rational Python verifiers (1,177/1,177, 30/30, all 76 Hermitian single-qubit four-factor (q = 4, m = 3, third bit idle) Hermitian phase relaxation, and 4/4 MacWilliams dual identity checks; zero floating-point operations). The bundled Init-only Lean 4 formalization covers the algebraic core lemmas (stated under commutativity; not re-run locally after comment alignment).

Open question. Counting argument for n = 3: Akella, Iizuka, and Miyata [cited in the paper] (§VI) note that the n = 2 collapse admits a simple Coxeter-structure counting explanation and ask explicitly whether a similar counting argument exists for n = 3. Can the slice-sum method of Theorem (in the paper) be extended to n = 3, or is a genuinely different mechanism required? Where to start tomorrow: test whether an analogous two-slice cancellation survives modulo 3 in the q = 4, n = 3 toric-code stabilizer …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| flag14-n2-422-reproduction-1.0.7.zip |  | `170b4bc8260a538ea18d710eba26c92e4d4f6dfd7db1f790170ae0c3c53e88b1` | [Zenodo](https://zenodo.org/records/25845676/files/flag14-n2-422-reproduction-1.0.7.zip?download=1) |
| Jung_2026_flag14-n2-422.pdf |  | `e82f8eaf3a20ec4f3206baf9d0fb20ef0f631f53a13c82766e2525ba8d1fb1a1` | [Zenodo](https://zenodo.org/records/25845676/files/Jung_2026_flag14-n2-422.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `StabilizerN2SignProduct.lean`: `'nonabelian_sharpness_sign_flip' depends on axioms: [propext, Quot.sound]`
- `verify_422_global_uniqueness.py` (-ISB, -ISBO): `STABILIZER_422_UNIQUENESS_PASS: 30/30`
- `verify_hermitian_phase_relaxation.py` (-ISB, -ISBO): `HERMITIAN_PHASE_RELAXATION=PASS hermitian=76 noncommuting=30 negative_full_mask=flip`
- `verify_macwilliams_dual_bound.py` (-ISB, -ISBO): `MACWILLIAMS_DUAL_BOUND=PASS cases=4/4`
- `verify_stabilizer_n2_sign_product.py` (-ISB, -ISBO): `STABILIZER_N2_UNIVERSAL_SIGN_STATUS=PASS checks=1177 (q4_all=64, q5_all=1024, high_q_stress=72, y_rich_nongraph=16, nona`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2027-01-01 | [10.5281/zenodo.25845676](https://doi.org/10.5281/zenodo.25845676) |
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25818247](https://doi.org/10.5281/zenodo.25818247) |
| 1.0.5 | 2026-12-21 | [10.5281/zenodo.25484239](https://doi.org/10.5281/zenodo.25484239) |

## Cite

```bibtex
@misc{jung25326383,
  author = {Jung, Henry Chan},
  title = {Universal two-replica sign cancellation in qubit stabilizer states and the finite-case closure of [[4,2,2]] distillation uniqueness},
  year = {2027},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25845676}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
