# Verification and Build Run Record (Version 1.0.3 · December 25, 2026)

- **Manuscript:** Circular-to-Linear Reduction and the Two- and Three-Puncture Hypercube Hierarchy in Randomized Littlestone Learning
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Update Basis:** Post-release review revision of v1.0.2 (`10.5281/zenodo.25602334`): fixed the `s >= 4` counterexample in `Open Questions` (`P = {000,100,010,001}` gives `RL = 7/8` at `n = 3`; `8/70` give `7/8`, `62/70` give `1`; all `1,820` at `n = 4` give `7/4`), corrected Filmus et al. bibliography page range (`PMLR 195:773--836`), added Remark 1 induction/tree-halving equivalence sketch at `p = 1/2` and clarified `RL_p` is introduced here, clarified `s = 0, 1` (`n = 1` singleton) base cases in Section 3, refined abstract attribution for Daga and Ramu, rejected unexpected CLI arguments in `verification/verify.py`, extended `p_circ` check to `j in {1, 2}` (`p_circ=28`), and updated Page 1 house formatting (removed `\nolinkurl`, added `www.transoperability.org`, removed v1.0.2 DOI from v1.0.3 candidate header).
- **Verification Script:** `verification/verify.py` (`10,020` B, exact `fractions.Fraction` arithmetic, read-only, argument-free with CLI rejection and 2 built-in negative controls, AST counts `(0,0,0,0,0,0,0)`)
- **Witness Data:** `witnesses/circular_puncture_witnesses.json` (byte-identical to v1.0.2, `702` B)
- **Dual-Mode Strict Execution (`python3 -I -S -B -W error` vs `python3 -I -S -B -O -W error`):**
  - Output: `CIRCULAR_PUNCTURE_PASS circ=14 p_circ=28 p2=9 p3=10 neg=2`
  - Exit codes: `0 / 0`, empty stderr, identical stdout (`DIFF=0`).
  - Invalid CLI flag test (`verification/verify.py --bogus`): exit code `1`, stderr `usage: verify.py (no arguments; negative controls are built in)`.
- **Previous Public Versions:** v1.0.2 (`https://doi.org/10.5281/zenodo.25602334`), v1.0.1 (`https://doi.org/10.5281/zenodo.25548457`), v1.0.0 (`https://doi.org/10.5281/zenodo.25316696`); Concept DOI (`https://doi.org/10.5281/zenodo.25316695`).

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25630121
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
