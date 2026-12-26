# RUN_RECORD — kagome-interference-lines v1.0.1

- **Version**: 1.0.1 (2026-12-24)
- **Concept DOI**: `10.5281/zenodo.25579682`
- **Previous version**: v1.0.0 (`10.5281/zenodo.25579683`)
- **Author**: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326

## Verification Summary (2026-12-24)
1. `python3 -I -S -B -W error verification/verify_kagome_interference_lines.py` and `-O`:
   - `AST_VIOLATIONS: 0`, `GATES_PASSED: 16/16`, `OVERALL_STATUS: PASS`, exit 0
   - `CANONICAL_DIGEST: 1aa71645f3ae4c7ed7682785b65618c851f160cea80f3d23ace2261354a906c3`
2. `python3 -I -S -B -W error verification/verify_kagome_interference_lines_second.py` and `-O`:
   - `ast_hits=0`, `SUMMARY checks=15 passed=15 failed=0`, `VERDICT=ALL_PASS`, exit 0
   - `CANONICAL_DIGEST=7a336c7376a9ef09798bacb88416e4b07e2db1547aaab2912f639b1c931feaca`
3. `python3 -I -S -B -W error verification/check_independent_kagome_interference_lines.py` and `-O`:
   - `ALL_OK`, exit 0
4. Negative control `python3 -I -S -B -W error verification/check_independent_kagome_interference_lines.py --negative`:
   - `FAIL S2 ... SOME_FAIL`, exit 1 (negative control rejected as expected)
5. C replay `gcc -std=c99 -O2 -Wall -Wextra -Werror verification/replay_kagome_interference.c -o /tmp/replay_kagome_interference && /tmp/replay_kagome_interference`:
   - `OVERALL=PASS`, exit 0
6. `pdflatex` (2 passes on `paper/main.tex`):
   - `main.pdf`: 5 pages, 373,914 bytes, zero errors, zero undefined references.
7. Lean formalization: `proof_files/KagomeInterferenceLines.lean` header comments aligned with v1.0.1 manuscript claims (no Lean compiler invoked in this environment; exact algebraic/rational nullity certified by Python verifiers above).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25610466
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
