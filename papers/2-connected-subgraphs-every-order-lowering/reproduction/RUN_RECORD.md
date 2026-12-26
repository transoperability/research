# Run Record — 1.0.2 (2026-12-26)

Version: 1.0.2 (post-release review revision of v1.0.1 `10.5281/zenodo.25628825`; Concept DOI `10.5281/zenodo.25618244`)

## Deterministic Verification Record (v1.0.2)

- Paper PDF (v1.0.2 candidate build): `paper/main.pdf` (5 pages A4, 271,943 bytes, SHA-256 `125db67d11344df8d48612a42eade3a6d593bde0cfbe225813e7fbe7a139bc69`; `pdflatex` 3 passes, 0 errors, 0 warnings, 2 minor overfull hboxes at 4.78pt/9.72pt; `pdftotext -bbox` max `xMax=545.44` on width `595.28`, 0 overflows)
- Paper PDF (deposited v1.0.1): 102,097 bytes, SHA-256 `e148b4f935938138e157ab9f72bc33fb70b8509958e9dff9bb1610e7beed7e06`, typeset with Tectonic (historical v1.0.1 candidate `pdflatex` build: 5 pages A4, 270,932 bytes, SHA-256 `d46f3ac8fa0cab58656a337646e8954a066f04fa865aaff322b5b452f2a73bd3`).
- Author header on p. 1: `Henry Chan Jung`, `B2AGI · TRANSOPERABILITY`, both `www.transoperability.com` and `www.transoperability.org`, single `ORCID 0009-0007-6512-3326`, `December 26, 2026 · Version 1.0.2` (no own-version DOI line; previous version v1.0.1 `10.5281/zenodo.25628825`).
- `pdfinfo`: `Author: Henry Chan Jung`; `Keywords: 2-connected subgraphs, minimum degree, vertex connectivity, disjoint paths, Ozeki–Ueoro counting, polynomial-time algorithm`
- `scripts/check_independent_tianye.py` (`python3 -I -B` vs `-I -B -O`): `DUAL_MODE_DIFF=0`, `SUMMARY 12/12 ALL_PASS`, stdout SHA-256 `c453d8d82546a0db3b44f9fc66a280738bedea5ff4edc121462434162a1363b7`; `--mutate 1..5`: 5/5 exit `1`; `--bogus`: exit `2`.
- `scripts/tianye_2612_39670_arith.lean`: unchanged from v1.0.1; Pure `Init` Lean 4.35.0, 16 theorems, 0 `sorry`, 0 imports (not re-compiled in this environment; Lean 4 CLI is unavailable here).

## Status Note (v1.0.2)

Title, Abstract, Section 2, Theorems 2–3 (`target; proof sketch`), Theorem 1(1) and 1(3), and Open Questions (a) (Kashima attribution) are all aligned with the current proof status: the constant `2` is a target supported by machine-checked integer inequalities and finite instances, not yet an established theorem.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25642606
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
