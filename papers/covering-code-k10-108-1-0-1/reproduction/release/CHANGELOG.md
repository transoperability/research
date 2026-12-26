## 1.0.3 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.2.

## Second scrub pass — 2026-12-07

A second, deeper scrub opened every nested archive. Packaging cleanup only; results unchanged.

- `added/profile-warp/PROFILE_WARP_REPLAY.zip`: all member paths under the internal top-level directory were renamed to neutral `profile/<label>/` names, and the internal bundle file names were replaced. Path strings inside the scripts and records were rewritten to match.
- References to external working directories inside that bundle were replaced by `external/`. A per-run environment line was replaced by `./env.sh`; a temporary library name lost its working prefix.
- Three working notes in that bundle were rewritten in English (`REPRODUCE_v04.md`, `K16_DEFINITION.md`, `BRANCH_TRANSFER.md`); directory tables, numbers and hashes unchanged.
- Seat names, a third-party generator name, operation names and working-language notes removed from the same bundle.
- `SHA256SUMS` at the package root, under `release/` and inside the nested bundle recomputed; file hashes quoted inside `COVERAGE.json` updated where the file content changed.

No certificate, catalog table, `.jsonl` payload or verification output was altered.

## Provenance note — public re-issue, 2026-12-07

This record was re-issued after a security review of the public archive. The following
internal working identifiers were removed from the public package. No mathematical
claim, certificate, witness or verification result was changed.

- Internal archive paths and operation names replaced by neutral labels in `added/profile-warp/COVERAGE.json`, `added/profile-warp/LEGACY_ARCHIVE_MEMBERS.tsv`, `added/profile-warp/README.md`, `release/evidence/REPLAY_MAP_154.tsv`; `check_full.py` comment cleaned.
- an internal replay bundle inside `added/profile-warp/` was renamed to a neutral file name; its contents are unchanged.

All SHA-256 manifests inside the package were recomputed.
- `paper/main.pdf`: document properties (Title/Author/Subject/Keywords) set to match the record metadata, so the file itself carries the author. No recompilation; page content unchanged.

# Changes

## 1.0.1

- Clarifies the final certificate checks and how to reproduce them.

## 1.0.0

- Applies the semiflip proof to all 24 cells with c below 50 and the common 50+57 proof to all 22 cells with c=50.
- Adds the whole-cube transfer and a proof route for each of the 154 cells. The profile replay uses archived certificate verification at its verified scope.
- Packages the 154-cell map with the 30-cell packing replay and the 53-cell profile replay.
