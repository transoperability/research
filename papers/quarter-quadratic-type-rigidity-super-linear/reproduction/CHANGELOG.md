# Changelog

## Version 1.0.3

### Summary of Changes from Version 1.0.2 (post-release review)

- **Version bump and release packaging:** Bumped the release version to `1.0.3` (above public `1.0.2`), updating `main.tex`, `verify_quarterquad.py` header metadata, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, and the compiled PDF filename `quarterquad_1.0.3.pdf` (`199273` bytes, 12 pages A4, SHA-256 `4640c1bad1b34a14d176826efcb3db90bd5e89a7b38c4b6bc2531ac2688a4622`).
- **Scope phrasing alignment:** Replaced the word `universal` in the abstract and text of `main.tex` with plain statements of the proved scope (`upper bound` for the companion ceiling, and `the general statements for all d >= 8 and all admissible K rest on the proofs`; the literal published title of the cited companion reference in References is unchanged).

## Version 1.0.2

### Summary of Changes from Version 1.0.1 (post-release review)

- **Section 5 status updates (post-release review):**
  - Updated *Start here* to record that at `d = 13` the symmetric complementary modular 2-basis `(57, {5, 8, 14, 25, 26, 28, 29, 31, 32, 43, 49, 52})` already surpasses `W_{3,6,2}` (`e = d = 13`, `t = 44`, `t - e = 31 > 29`, verified directly for `ell = 2, 3, 4`).
  - Narrowed Open Item 2 (*Parity-free lifting*) to remove the settled boundary pair `(h, b) = (2, 2)` from the open list, noting that `W_{2,2,ell}` (`m = 19`, `N - 2a = 0`) satisfies `d_m = e = 7` and `t - e = 5` with a unique optimal shift (computed directly for `ell = 2, ..., 6`, with identical height-band separation for all `ell >= 4`).
- **Disclosure and formatting alignment:** Moved the AI-use disclosure into a standalone unnumbered `Use of AI tools.` paragraph immediately before References, updated the version label to `1.0.2`, and synchronized `verify_quarterquad.py` header metadata, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, and `SHA256SUMS` to the deterministic 12-page A4 PDF.

## Version 1.0.1

### Summary of Changes from Version 1.0.0 (post-release review)

- **Title and bibliographic alignment:** Shortened the manuscript title to *Quadratic Type Excess and Fixed-Drop Lifting in Numerical Semigroups* for clarity across neighbouring fields; corrected the printed titles of companion references `doi:10.5281/zenodo.25457758` and `doi:10.5281/zenodo.25467289` to match their published Zenodo records; added `doi:10.1007/bf02941296` to Mrose (1979); and updated Section 5 (*Status of Open Questions and Remaining Problems*) to record that subsequent all-height companion releases (`doi:10.5281/zenodo.25472165`, `doi:10.5281/zenodo.25472285`) settled the unrestricted quadratic constant `1/2` and the `d = 5, 6` threshold, framing the remaining two-layer and parity-free lifting problems in Settled / Open / Decisive step / Start here format.
- **Proof and theorem repairs (from post-release review of v1.0.0):**
  - Tightened Lemma 2.1 (`lem:twolayer`) and Theorem 2.2 (`thm:W`) to require `ell >= 2` (since `ell = 1` collapses `t` and `d_m`, e.g., `W_{2,3,1}` has `t = 4`, `d_m = 4`), and extended the range of `b` to `b >= max(3, 2h - 2)` (covering `b = 2h - 2` for every `h >= 3`, yielding the `+2` improvement `(d^2 - 4d - 1)/4` for all `d == 3 (mod 4)`, `d >= 11`).
  - Added complete, self-contained proofs of the general shift-uniqueness claim (Claim 3 of Theorem 2.2) and the lifted shift-uniqueness claim (Theorem 3.1), plus the parity hypothesis (`K` odd when `m_0` is odd) in Theorem 3.1.
  - Added five improved symmetric complementary witnesses for `d = 8, ..., 12` surpassing `W_{h,b,ell}` (reaching `29/121` at `d = 11`).
  - Hardened `verify_quarterquad.py` with zero-float exact rational arithmetic, `-O` byte-identical output, and five genuine `--negative` boundary traps exiting with status `2`.
- **Metadata and integrity:** Synchronized `CITATION.cff`, `README.md`, `RUN_RECORD.md`, and `SHA256SUMS` to the deterministic 12-page A4 PDF.
