# Changelog

## 1.0.4 — 2026-12-16
- Removed `lean/build_bridge.sh` shell wrapper and `subprocess` / `assert` / `__debug__` optimization guard from `verify.py`, `code/encoder.py`, and `code/verify_3345.py` so every Python entry point runs with no CLI arguments under both `python3 -I -B` and `python3 -I -B -O` with 0-byte diff.
- Added the author-responsibility sentence to `Use of AI tools.` in `paper/main.tex`.

### Prior 1.0.4 notes (2026-12-15)
- Added explicit first-page explanation of the simultaneous four-position question-selection obstruction for (3,3,4,5) (each 3-peg projection resolves in 5, no single list of 5 works for all four, 6 suffice).
- Explicitly separated the 114-cell regime partition (39/67/8) from the 7 new lower bounds (106 sub-product + 1 Bailey + 7 new).
- Explicitly separated verification scope between the 12 cells with retained CNF/DRAT certificates (5 new, 7 replays) and the 102 cells with archived drat-trim execution logs and CNF digests only.
- Aligned page-1 metadata, homepage URLs, keywords, and factual AI disclosure; added `code/verify_v104_audit.py` (pure-integer dual-mode audit); synchronized `README.md`, `CITATION.cff`, `RUN_RECORD.md`, and `SHA256SUMS` to v1.0.4.

## 1.0.3 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.2.

## 1.0.1 — 2026-11-29
- Clarifies the verification and replay documentation.

## 1.0.0 — 2026-11-27
- First public release.
