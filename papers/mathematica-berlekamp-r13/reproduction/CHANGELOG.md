## 1.0.7 — 2026-12-20
- Removed non-deterministic `elapsed_s` wall-clock field from `verification/census_r57.py` stdout (and unused `time` import) so `python3 -I` and `python3 -I -O` produce byte-identical output.
- Clarified `census_r57.py` docstring to state explicit checks (`if bad:` / `if wrong:`) rather than `assert`; zero `assert` statements exist in `census_r57.py`.
- Re-sealed root `SHA256SUMS` (67/67 entries). Paper PDF, mathematics, and certificates are unchanged from 1.0.7.

## 1.0.7 — 2026-12-15

- Packaging repair only (mathematics, `paper/main.tex`, `paper/main.pdf`, and all verification scripts unchanged from `1.0.7`):
  - Added `witnesses/SHA256SUMS` (3/3 witness entries) to the root `SHA256SUMS` manifest so root `SHA256SUMS` covers all 67 non-manifest files in the archive (excluding root `SHA256SUMS` itself).
  - Updated `CITATION.cff` version to `1.0.7` and recorded current `1.0.7` verification commands in `RUN_RECORD.md` separately from the preserved `1.0.7` baseline.

## 1.0.7 — 2026-12-13
- Separated the order-13 witness and Walsh upper-bound window (62 <= R_13 <= 64, 45/13^(3/2) < 1) from the three-stage all-order uniform bound (n <= 241 bottleneck at n=57 giving 433/57^(3/2); 242 <= n <= 664 Hadamard embedding; n >= 665 dyadic embedding) and the open exact values (Table 2).
- Added pure-integer verifier `verification/verify_stage_separation_v1.py` (13 checks, verified identically under `-I -B` and `-I -B -O`).
- Updated PDF keywords (all 4 common keywords), visible Keywords line, project URLs, and `CITATION.cff`.

## 1.0.6 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.5.

## Third scrub pass — 2026-12-07

Packaging cleanup only; the paper and every certificate are unchanged except where stated.

- `witnesses/SHA256SUMS` was a copy of an authoring-directory manifest: it listed nine paths that do not exist in the package (`PRESEAL.md`, `REPORT.md`, `focus_climb.c`, ...), so the local seal could never verify. It now lists the three witness files that are actually present. This is the only seal in the package that was broken; the top-level `SHA256SUMS` verified 65/65 before and after.
- The internal campaign ordinal was removed from the verifier's module docstring. No output line carried it.
- Section A.6 of the paper and `README.md` now state the pre-computation commitment explicitly: the sealed text is not published, its SHA-256 is. The file name of the unpublished note no longer appears. The paper was recompiled (22 pages, unchanged).

## 1.0.5 — 2026-12-07
- Packaging cleanup; results unchanged. Internal identifiers and internal repository paths removed, PDF metadata (title, author) set in the preamble.

# Changelog

## 1.0.4 — 2026-12-05
- Archive adds verification/census_r57.py, which drives the order-57 recursion of verify_berlekamp_v6.py and prints one_sided_histograms=59, surviving_pairs=106 and cert_min_positive_gap=924; Section 'Threshold exclusions at orders 46, 57, 109, 145' now cites that print line in place of the unsupported 'generator absent' wording. No claim, table or bound changes.

