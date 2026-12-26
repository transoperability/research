# Changelog

## 1.0.6 — 2026-12-24
Post-release review revision:
- **Verifier token and witness JSON alignment (critical scope fix):** Changed the `verify_tree8_all23.py` success token from `DRAT` to `DRAT-flag-only` because the verifier checks the JSON `drat_verified` flag rather than executing `drat-trim` (the six large `.cnf`/`.drat` certificate files live in the companion archive indexed by `certificates/COMPANION_MANIFEST.txt`). In `witnesses/tree8_all23.json`, added `schedule_len` to all 23 records, set `opt_d2: null` on the three branching trees (`tree8_09`, `tree8_16`, `tree8_19`) so optimality is not claimed without the completeness reduction, and fixed certificate path prefixes from `certs/` to `certificates/`. Updated Appendix A.1 to quote `DRAT-flag-only` verbatim.
- **Proposition `prop:d2-lower` proof wording:** Replaced the ambiguous propagation sentence with the explicit outer-operator argument distinguishing $i \notin \{x, y\}$ and $i \in \{x, y\}$.
- **Abstract:** Noted explicitly that the `drat-trim` certificates live in the companion archive indexed by `certificates/COMPANION_MANIFEST.txt`.
- **Metadata:** Updated version/date to `1.0.6` (`24 December 2026`) in `paper/main.tex`, `README.md`, `CITATION.cff`, and `RUN_RECORD.md`.

## 1.0.5 — 2026-12-23
- Released as 1.0.5: version 1.0.4 was already published (10.5281/zenodo.25548156); this is candidate 1.0.4-rc2 under the next version number.
- Packaging: moved the six large `.cnf`/`.drat` certificate files (~5.9 MB compressed) into a companion certificate archive to keep the main paper archive well under 1 MB. Added `certificates/COMPANION_MANIFEST.txt` with exact sizes and SHA-256 digests; updated `verification/solve_tree8_all23.py` to verify against the manifest (and byte-for-byte on disk whenever the companion files are unpacked).
- Post-release review correction in Section 4.1, item 1 (*Phase scaling and depth-one completion*): replaced "(end of Pass 2 minus its final step, 7+6=13)" with "(the final call of Pass 2, 7+6=13)", since call 13 is the final call of Pass 2.
- All schedules, Propositions 1 and 2, certificates (three `.cnf`/`.drat` pairs), and dual-mode verification outputs are unchanged from 1.0.3.

## 1.0.3 — 2026-12-16
- Replaced external depth-increment attribution for the $n=8$ caterpillar lower bound with a self-contained depth-two proof (Proposition `prop:d2-lower`): combining the classical $2n-3$ depth-one bound for four-cycle-free graphs with an $n-2$ propagation bound after the last depth-one fact $K_i s_j$ ($i\neq j$) is acquired under both $M_2$ and $R_2$, yielding $(2n-3)+(n-2)=3n-5=19$ (matching $3(7)-5=16$ in `doi:10.5281/zenodo.24977905`).
- Preserved the constrained 19-slot DRAT refutation scope for the three branching trees (`tree8_09`, `tree8_16`, `tree8_19`).
- Extended `verification/verify_tree8_all23.py` with `check_d2_propagation` (`d2_prop=86/86` across all 23 stored schedules and 20 caterpillar sweeps under both $M_2$ and $R_2$).
- Removed `\hbadness`/`\vbadness` suppression and applied `\usepackage[hidelinks]{hyperref}` in `paper/main.tex`.

- Converted `verification/solve_tree8_all23.py` to a read-only in-memory `encode_compact` SHA-256 replay against the archived branching-tree CNF certificates (removing external solver `subprocess` calls) and cleaned `README.md`/`CITATION.cff`/`RUN_RECORD.md`.
- Added Section 4.1 comparing pass-length scaling and the three branching topologies against the seven-vertex study (`doi:10.5281/zenodo.24977905`) and explicitly separating the proof scope of replay upper bounds, external four-cycle-free caterpillar lower bounds (`doi:10.5281/zenodo.24977798`, `doi:10.5281/zenodo.24977858`), and constrained 19-slot DRAT refutations.
- Upgraded `verification/verify_tree8_all23.py` to verify both Cooper et al. ($M_2$) and repeated-owner ($R_2$) initial states, depth-one completion calls (`13` vs `14`), and exhaustive $7!=5{,}040$ consecutive-incident edge-order counts across all 23 classes, with root-or-local witness path resolution.
- Aligned `paper/main.tex` metadata (`pdftitle`, `pdfauthor`, `pdfkeywords`, visible `Keywords.`, `transoperability.com` / `transoperability.org`) and updated `README.md` / `RUN_RECORD.md`.

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-12-02
- Archive only: internal process notes removed from the archive; the paper, results and checks are unchanged.
