# Changelog

## 1.0.5 (24 December 2026)
- Repaired `AliasedNMinus2` in `AllNCanalizingObservabilityAddendum.lean` to enforce `p ≠ q` (matching Definition 1) and repaired `self_canalizing_trap_impossible` to pick two distinct coordinates `p ≠ q` both `≠ i` (updating all 16 `halias` call sites; static audit clean, pending Lean 4 re-compilation).
- Disclosed absence of a Lean 4 toolchain in the packaging environment (`lean-toolchain` and build log not bundled).
- Downgraded the 341,022/816/0 Q5 counts to reported (not replayed by the bundled script) and updated verifier docstring.
- Added exact `F_maj4` checks for zero nontrivial trap spaces and both directed 8-cycles in `verify_all_n_canalizing_observability_addendum.py`, plus strict CLI argument validation (exit 2).
- Repaired bibliography (`thomas1981` DOI, added `kauffman2004`, split `richard2019` / `richard2022preprint`, renamed `kadelka2023` to `paul2020`).
- Added Q6 construction rule, clarified Case 2 lift and Case 3 Lean lemma correspondence, fixed page-1 URLs (`.com` and `.org`), removed branding keywords, and updated `CITATION.cff`.

## 1.0.4 (23 December 2026)
- Clarified Q5 and Q6 scan scopes, updated metadata/DOI headers, aligned Acknowledgments, and refreshed checksums.
