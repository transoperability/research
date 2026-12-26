# Run Record — 1.0.4 (2026-12-26)

Version: 1.0.4 (post-release review revision of v1.0.3 `10.5281/zenodo.25628609`; Concept DOI `10.5281/zenodo.25579995`)

## Deterministic Verification Record (v1.0.4)

- Paper PDF (v1.0.4 candidate build): `paper/main.pdf` (6 pages A4, 294,777 bytes, SHA-256 `80f2b261baded583dcbb02dbe79653700494606f62e9678e0d57fc3e03a2750e`; `pdflatex` 3 passes, 0 errors, 0 warnings, 1 pre-existing 1.36pt overfull hbox at lines 166–167; `pdftotext -bbox` max `xMax=537.10` on width `595.28`, 0 overflows)
- Paper PDF (deposited v1.0.3): 110,836 bytes, SHA-256 `c3944a2e99e48001af0d4ec3ae00d0002b1ed4310673b3b6a9ed5f9f6aeb188b`, typeset with Tectonic (historical v1.0.3 candidate `pdflatex` build: 6 pages A4, 277,351 bytes, SHA-256 `68e646b9d1f1c702c47bbf7d3978722920a04a9ba5ba9148449a95906994dda2`).
- Author header on p. 1: `Henry Chan Jung`, `B2AGI · TRANSOPERABILITY`, both `www.transoperability.com` and `www.transoperability.org`, single `ORCID 0009-0007-6512-3326`, `December 26, 2026 · Version 1.0.4` (no own-version DOI line; previous version v1.0.3 `10.5281/zenodo.25628609`).
- `pdfinfo`: `Author: Henry Chan Jung`; `Keywords: Hegselmann–Krause dynamics, opinion dynamics, non-ellipsoidal norms, periodic orbits, convex geometry, Olovjanishnikov theorem`
- Primary verifier (`scripts/verify_hk_nonellipsoidal.py`, `-I -B` vs `-I -B -O`): `DUAL_MODE_DIFF=0`, stdout SHA-256 `fbd9056cb00501c0de86ceb553ff81675de997da401a96811becccdd1f382404`, `HK_NONELLIPSOIDAL_ALL_CHECKS_PASSED`, `--negative` and `--mutate 1..4` exit `1`.
- Independent 6-pillar audit (`scripts/audit_hk_nonellipsoidal.py`, `-I -B` vs `-I -B -O`): `DUAL_MODE_DIFF=0`, stdout SHA-256 `8f99853c0a42230177d31bfe5d4815c49a7a0e4ca36cfdee80e9c35b6af48e43`, `OVERALL_STATUS: PASS (6/6 PILLARS)`, `--negative` and `--mutate 1..4` exit `1`.
- Lean 4.35 (`scripts/hk_nonellipsoidal_identities.lean`): unchanged from v1.0.3; pure `Init`, zero `sorry`, 13 algebraic identity theorems (not re-compiled in this environment; Lean 4 CLI is unavailable here).

## Status Note (v1.0.4)

Theorem 1 is explicitly **conditional** across Abstract, Main Theorem, Step 6, Open Questions, and the verification-scope table on the three measure-theoretic obligations (A)–(C) in Step 3 and the dual-density obligation `closure(F_D) = bd(B^o)` in Step 5 (needed only under the standing assumption `det(f_1,f_2,f_3) = 0`).

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25642111
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
