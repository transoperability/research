# Changelog

## 1.0.0 (26 December 2026)

- Initial release candidate manuscript (7 pages, A4) classifying normalized binomid polynomials of degree 4 (24 polynomials) and reflected binomid polynomials in degrees 2–7 (1, 1, 1, 1, 2, 3), explicitly conditional on Theorem 1.1 of Voloshyn (`arXiv:2612.32680v1`).
- Added the every-prime-power hit-list remark noting that all 24 quartics pass at each prime power individually.
- Added the three resolved follow-up results: triple zero in degree 5, two signed reflected polynomials in degree 11, and failure of the Farey product family at $T(2)$ for $4 \le N \le 200$.
- Documented exact Lean 4 scope (`T01`–`T11` only, `T06` uses `Classical.choice`), Python `assert` caveat (no `-O` claim), and `google-deepmind/formal-papers-2023` citation.
- Bundled cleaned Python, C99, and Lean 4 source files matching byte-for-byte on output (`FNV1A_64=7f861498c2f6e57a`).
- **1.0.0 (2026-12-26):** Added the Acknowledgments section immediately before AI Disclosure and renamed the bundled PDF to `paper/binomid-degree4-reflected_1.0.0.pdf` (removing the `-rc1` suffix). All theorems, tables, proofs, and verification scripts are unchanged.
