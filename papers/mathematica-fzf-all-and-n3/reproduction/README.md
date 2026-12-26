# Reproduction archive

Sharp path-subdivision thresholds in fault-tolerant zero forcing

## Replay

Check file integrity with `shasum -a 256 -c SHA256SUMS`. Run these commands from the unpacked archive root. The numerical enumerators require Python 3.9 or newer and a C++17 compiler.

- `cd evidence && python3 -I -B verify.py`
- `cd evidence && python3 -I -B fort_case_without_path.py`
- `cd evidence && python3 -I -B replay_graph_atlas.py`

The finite calculations check the cases specified in the manuscript. The general arguments are in the manuscript.
