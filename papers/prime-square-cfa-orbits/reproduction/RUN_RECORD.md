# Run Record — Version 1.0.0 (December 25, 2026)

## LaTeX Build
- Command: 3 passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- Output: `paper/main.pdf`, 6 pages A4, 533,761 bytes
- Log check: 0 errors, 0 warnings, 0 overfull hboxes, 0 underfull hboxes

## Verification Runs
1. `python3 -I -S -B -W error verification/verify_wu_wang_zha_2612_41127.py`
   - Exit: 0, stderr: 0 B
   - Output token: `STATUS=PASS_ALL`, `FNV1A_64=ba83054847d7f300`
2. `python3 -O -I -S -B -W error verification/verify_wu_wang_zha_2612_41127.py`
   - Exit: 0, stderr: 0 B, byte-identical stdout to standard mode
3. `gcc -std=c99 -O2 -Wall -Wextra -Werror verification/verify_wu_wang_zha_2612_41127_c99.c`
   - Exit: 0, stderr: 0 B, byte-identical stdout to Python verifier
4. `python3 -I -S -B -W error verification/independent_check_florentine_orbits.py`
   - Exit: 0, stderr: 0 B, output token: `RESULT ALL PASS`
   - `-O` mode byte-identical
5. `gcc -O2 -Wall -Wextra verification/independent_maxclique_hp_cfa.c` run with argument `3`
   - Exit: 0; `rows compatible with row0 = 21`, `edges(i<j)=0`, `max clique in compat graph=1 => max equivariant rows=2`
   - Not re-run with argument `5` in this packaging environment.
6. `verification/wu_wang_zha_2612_41127_florentine_orbit_obstructions.lean`
   - Not re-compiled in this packaging environment (no Lean 4 toolchain installed).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25630144
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
