# Trust base

- **Lean [L]:** Lean 4.35.0 (pinned). The witness theorems use `native_decide`, so Lean's compiler and code evaluation are trusted in addition to the kernel and the axioms printed by `verify.py lean`.
- **Python replays [C]:** Python 3.11+ with assertions enabled; scores are recomputed from the game rules independently of the search code. NumPy for `blackpeg65/check_lower.py`; pynauty 2.8.8.1 for the optional binary searches.
- **DRAT [C]:** `drat-trim` (vendored source in `first_question/vendor/`), the CNF of the stated encoding (`first_question/ENCODING_SPEC.md`). The solvers are not trusted.
- **Human proof [H]:** the induction of the all-colours theorem (`all_colours/PROOF_ALL_COLOURS.md`).
- **Published theorems [P]:** Jäger–Peczarski 2009, 2011, 2015 (lower bounds and table values).
