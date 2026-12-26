# Changelog

## Version 1.0.2 (2026-12-24)

- Post-release review revision: replaced `(injective only on positive Z)` in the Abstract with `(kernel {+-(1,1)}; in particular R is injective on positive Z)`, matching Corollary 1(2).
- No theorems, proofs, verification scripts, or Lean 4 files changed relative to v1.0.1.

## 1.0.1-rc1 (2026-12-24)
- Post-release review revision against Zenodo record 25588591 (Concept DOI 10.5281/zenodo.25588590).
- Narrowed abstract wording so the coefficient-vector form `c = (1, alpha, alpha, alpha, beta, gamma, 0)` is introduced specifically in the `Z_par Z_perp` sector sentence rather than appearing global.
- Added full authors (`Y. Ji, J. Schoenleber, R. S. Sufian, and S. Syritsyn`) and `[hep-ph]` tag to `ext2026` (`arXiv:2612.22533`), retained the exact title of `MN2026unpol` (`arXiv:2609.40205`), and removed the unverified `p. 21` pointer for `ext2026`.
- Defined `M_k := Delta tilde{M}_k^g` in Section 1 for the collapse identities.
- Clarified in the Remark that the `d`-identity `2gg = zz + zp + pz` holds identically in `d`, hence at `O(epsilon)` as well.
- Added topic `pdfkeywords` in hyperref metadata and updated the Lean 4 table status note to state no `sorry`/axioms without claiming recompilation.
- Note for deposit metadata: public deposit title should match the manuscript title ("Sector-by-Sector Classification of Coefficient Vectors in One-Loop HVBM Polarized Gluon Mixing").
- Recompiled PDF (5 pages A4, 0 warnings/errors/overfull), refreshed `SHA256SUMS` and archive.

## 1.0.0-rc2 (2026-12-24)
- Post-release pre-flight citation check: updated bibliographic titles for `arXiv:2609.40205` and `arXiv:2612.22533`.

## 1.0.0 (2026-12-24)
- Initial short note.
