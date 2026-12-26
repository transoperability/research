# Run Record — INTAKE-QUIN-15 (1.0.1)

- **Date (KST):** 2026-12-20
- **Integration Verifier (`verify_quin15_integration.py`):**
  - `python3 -I -B` vs `python3 -I -B -O`: `RC_STD=0`, `RC_OPT=0`, `DUAL_MODE_DIFF=0` bytes.
  - Output: `QUIN15_INT_PASS b19=11628 fk_n=23 n20_23=[9316, 11781, 14706, 18145] d58=2380 h774=3060 u13_margins=[-1, -79, -157, -235] tau159=5 core159_t0=78 core159_t1_d2=[(0, 3), (4, 9), (6, 3)] core159_t2_d3=[(0, 19), (10, 1)]`
  - Negative control (`--neg-d58`): `RC_NEG=1` (`FAIL: D(58) != 2380`).
- **Revision Addendum (2026-12-20, 1.0.1):**
  - Added exact local pair-constraint deletion-allowance thresholds and proof at the end of Theorem 2 (`core159`): $t = 1$ requires deleting $2$ pair constraints (profile `{0:3, 4:9, 6:3}`); $t = 2$ requires deleting $3$ pair constraints (profile `{0:19, 10:1}`). Explicitly scoped as local compatibility thresholds only; global feasibility at deficit cap $715$ remains open.
  - Extended `verify_quin15_integration.py` with pure-integer exact enumeration of the canonical core `159` deletion profiles ($t = 0, 1, 2$).
  - Updated `paper/main.tex`, `CITATION.cff` (`type: article`, DOI `10.5281/zenodo.25396566`), `README.md`, and `RUN_RECORD.md` to Version `1.0.1`.
  - Archived certificates under `certificates/` unchanged verbatim.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25448512
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
