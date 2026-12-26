# Changelog

## 1.0.1 (25 December 2026)

- Fixed the printed prefactor in `eq:det3fac` (Theorem 1) by removing the extraneous Vandermonde square factor `(x-y)^2 (y-z)^2 (z-x)^2` and deleted the accompanying normalization-factor sentence. Added verifier gate `G2F_PRINTED_DET3_FACTORIZATION` checking the exact printed formula (including `(2,3,5;2,4,8) -> 27/24500`).
- Added a complete algebraic proof of Theorem 1 (with exact factorizations for `U - L` and all four `(x,z)` / `(y,z)` minor endpoint inequalities), removed the unarchived companion-test reference, and added the proof of `R in (1, y/x)` in Corollary 2.
- Added a boundary rank-drop paragraph at the end of Section 2.
- Specified all inputs, shift conventions (`M_0(0)=0`, `M_0(1)=M_1=1`), increment-concavity definition (`M_4 <= 23/10`), and proper `3x3` submatrix intervals before Theorem 3, and added a vector TikZ diagram (Figure 1) illustrating the crossing of `I_{q=0}` and `I_{q=1}`.
- Corrected the Veneziano integer-shift sample description (`p in {1,4,9,16,25}`, `M_p = sqrt(p)`) and explicitly defined the non-analytic kink test (`d=(1,2,5/2,3)` on `x=(1,2,3,4)`).
- Expanded the bibliography with Pick (1916), Nevanlinna (1919), Fasino--Olshevsky, Veneziano (1968), and Berman--Riva (`arXiv:2612.07430`), clarified scope (no new mass bound; abstract sequences), and tightened origin-inclusive strict concavity in Proposition 4.
- Cleaned cover page metadata (removed draft DOI text, added `transoperability.org`, expanded `pdfkeywords`).
- Updated `evidence/verify_regge_pick.py` to version `1.0.1`: documented exploratory gates (`G1`, `G2E`, `G4A`--`G4C`), removed the unused seal constant, switched `--mutate 3` and `--mutate 4` to input mutations, and expanded `--negative` to four deliberate false claims.

## 1.0.0 (23 December 2026)

- Initial release.
