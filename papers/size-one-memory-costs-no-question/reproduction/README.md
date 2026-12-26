# Size-one memory in Mastermind without repeated colours (v1.0.1)

Size-one strategy replay, independent unlimited-memory minima for fourteen no-repeat Mastermind games (including the explicit 163-entry size-one strategy table and exhaustive depth-5 lower bound for the $(5,5)$ permutation game with $120$ codes, $s = u = 6$), and Lean 4 formalisation of both the reach bound (`ab_bp_2c_stateless_wins_in_c`) and question legality (`legal_questions`) of the two-peg rule `stepBP` for all $c \ge 3$.

- **Zenodo record**: https://doi.org/10.5281/zenodo.24988949
- **Project**: https://www.transoperability.com/ · https://www.transoperability.org/

## Replay

From the extracted directory, check `shasum -a 256 -c SHA256SUMS` (or `sha256sum -c SHA256SUMS`) and run the following commands. Optional solver-dependent steps require PySAT / CaDiCaL.

- `cd verification/game && python3 -I -B game.py rep b 3 3`
- `cd verification/game && python3 -I -B game.py ab b 4 4`
- `cd verification/game && python3 -I -B game.py ab bw 3 6 --nolow`
- `cd verification/crosscheck && python3 -I -B verify_independent_minimax.py`
- `cd verification/crosscheck && python3 -I -B -O verify_independent_minimax.py`
- `cd verification/crosscheck && python3 -I -B verify_perm55.py`
- `cd verification/crosscheck && python3 -I -B -O verify_perm55.py`

Formal checks use Lean 4.35.0 (`Init`-only, `-DwarningAsError=true`):
- `cd verification/crosscheck && lean -DwarningAsError=true PeczarskiV12AB2cTheorem.lean && echo LEAN_RC0_NO_SORRY`

## Reference

- Gerold Jäger and Marcin Peczarski, *Bounding memory for Mastermind might not make it harder*, Theoretical Computer Science 596 (2015) 55–66, https://doi.org/10.1016/j.tcs.2015.06.039
- Gerold Jäger and Marcin Peczarski, *The number of probes in the AB game*, Discussiones Mathematicae Graph Theory 35 (2015) 607–617, arXiv:1306.1713

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25535039
