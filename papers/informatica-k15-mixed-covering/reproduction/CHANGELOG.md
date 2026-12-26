## 1.0.4 (2026-12-23)
- Pre-flight packaging repair: moved `certificates/a3_5_3_ge19.drat` (7.79 MB raw) and `inputs/a3_5_3_ge19.cnf` (1.93 MB raw) to the sibling companion dataset archive `informatica-k15-mixed-covering-certificates-1.0.4.zip` so the main reproduction ZIP stays under 0.4 MB.
- Removed `subprocess`, `tempfile`, `os`, and disk writes (`open(..., "w")`) from `verification/verify_k15_v1.py`, replacing the external solver call with direct read-only verification of the explicit 18-codeword $A_3(5,3)=18$ witness (all 153 pairs distance $\ge 3$). `verification/verify_k15_dependency_v2.py` also supports running both standalone (without companion files) and with the companion archive unpacked.

# Changelog

## 1.0.4 — 2026-12-23
- Following post-release review, restored the non-empty `verification/verify_k15_v1.py` (10,838 bytes) and `verification/mapping_k15_v1.md` (1,112 bytes) from baseline v1.0.2 (`doi:10.5281/zenodo.24978611`), replacing the zero-byte copies shipped in v1.0.3.
- Added Gate 8 in `verification/verify_k15_dependency_v2.py` to enforce non-empty presence of both restored files (`checks=8`, `fails=0`).
- Regenerated `SHA256SUMS` and verified strict dual-mode execution (`-I -S -B -W error` and `-I -S -B -O -W error`).
- Aligned `CITATION.cff` (`type: article`, version `1.0.4`), `README.md`, `RUN_RECORD.md`, and manuscript date/version.

## 1.0.3 — 2026-12-13
- Added explicit dependency separation (Section 4) distinguishing the inputs and certificates required by $A_3(5,3)=18$ (upper vs. lower bound), the $(20,25)$ split exclusion at $M=45$, and auxiliary covering/LP/MILP bounds.
- Added certificate-reusing preprocessing propositions: component-representative translation pinning for direct reuse of `inputs/a3_5_3_ge19.cnf` and `certificates/a3_5_3_ge19.drat`, linear-threshold preprocessing ($8m + M \ge 207$) across total sizes $M \in \{43, 44, 45\}$, and isolated-ball peeling invariance.
- Added pure-integer AST-verified `verification/verify_k15_dependency_v2.py` (tested identically under `-I -B` and `-I -B -O`).
- Cleaned internal shorthand in `verification/verify_k15_v1.py` and `verification/mapping_k15_v1.md`, fixed `CITATION.cff` and `README.md` titles, and aligned `paper/main.tex` metadata.

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
