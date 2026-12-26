# Reproduce

Unpack into an empty folder and run from there. `replay.py` first checks every file against `SHA256SUMS` and stops on a mismatch.

| Step | Command | Needs | Time (authoring host) |
| --- | --- | --- | --- |
| Light check | `python3 replay.py quick` | Python 3.10+ | < 1 s |
| All anchors | `python3 replay.py anchors` | Python | tens of seconds |
| Lean witnesses | `python3 replay.py lean` (or `--checker /path/to/lean`) | Lean 4.35.0 | seconds |
| Encoding audit | `python3 replay.py encoding` | Python | seconds |
| DRAT, LI lower bound 14 | `python3 replay.py drat --case lid13` | `drat-trim` | ~15 s |
| VeriPB (older alternate route) | `python3 replay.py pb` (or `--checker /path/to/veripb`) | VeriPB 2.3.0: `pip install git+https://gitlab.com/MIAOresearch/software/VeriPB.git@2.3.0` | ~20 s |
| DRAT, shape LI | `python3 replay.py drat --case lid14-isolated` | `drat-trim` | ~5 s |
| DRAT, shape LD | `python3 replay.py drat --case ld16-edge --proof /path/to/ld16-edge.drat.xz` | `drat-trim`, companion proof, ~1 GB temp disk | ~4 min |
| DRAT, LD15 | `python3 replay.py drat --case ld15` | `drat-trim`, ~2 GB temp disk | ~2 min |
| Manuscript | `tectonic main.tex` | tectonic | seconds |

The `quick`, `anchors` and `encoding` modes run entirely in Python. The `lean`, `pb` and `drat` modes check the hashes, unpack the proof into the folder given by `--out` (default: the current folder) and print the command to run with the external checker. A proof counts only when that checker prints `s VERIFIED` (DRAT) or `s VERIFIED UNSATISFIABLE` (VeriPB).

The light check and the full certificate replay are different things: `quick` re-checks witnesses and the finite case checks; the DRAT and VeriPB runs replay the refutations.
Results of the run that accompanies this package are in `RUN_RECORD.md`; a step that was not run there is marked SKIPPED, not PASS.
