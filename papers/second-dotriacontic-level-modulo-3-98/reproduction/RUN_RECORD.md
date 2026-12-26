# Run Record

- Target: MOD57264168970223481226273458862846808078011946889-DOTRIACONTIC (1.0.1)
- Date: 2026-12-24
- Precision: M_Y = 3^98, M_D = 3^95, block engine B_20 = 3^20 = 3486784401
- Verification: dual-mode pure standard library (math, sys), read-only, zero floats, deterministic across `-I -B` and `-I -B -O` (`passed=89 failed=0`, 0-byte diff, stdout SHA-256 `68743a1ebc854c2def7adb0e30baf32fa9d74e51a608e2d0d2a1387094d3b573`).
- Mutation checks: `--mutate 1` (`T_98`), `--mutate 2` (`Q9_32_new_19_entries`), `--mutate 3` (`B20_defect_zero_mod3p98`), and `--negative` (alias for `--mutate 1`) each exit `1` (`passed=88 failed=1`). Unknown arguments exit `2`.

## Revision note (1.0.1)

- Added complete Section 1 definitions (quartic Hensel factorization, canonical $T_k$, $q_k$, $Q$, $\gamma$, $y$, $d$, $P_0, S_1, e_2$, $u_{3^t}$), independent direct square-root verification of $m \le 32$ ($0/120$ mismatches), full polynomial support intervals (`[64,129]` through `[56,124]`), clarified mod-$3 \to$ mod-$9$ comparison wording, extra verifier assertions for $c_{28..31}$ and $m=28..30$ valuation counts, `--negative`/exit `2` CLI handling, and Rosen/Zhao multiple harmonic sum connection.
- Concept DOI: https://doi.org/10.5281/zenodo.25542383 (prior v1.0.0: https://doi.org/10.5281/zenodo.25542384)
- Typeset cleanly with 2-pass `pdflatex` (5 A4 pages, 0 errors, 0 Overfull `\hbox`).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25612619
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
