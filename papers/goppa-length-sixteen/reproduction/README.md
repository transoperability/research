# A binary irreducible Goppa code of length sixteen and Patterson decoding, reproduced

Replay archive for the paper (Zenodo record doi:10.5281/zenodo.24966722). Contents: `main.tex` (paper source),
`verify_goppa_patterson_exact.py` (Patterson decoding of all 137 error patterns of weight at most two, three negative controls),
`check_distance.py` (independent parity-check construction, enumeration of all 65,536 words, weight distribution, syndromes),
`GoppaPattersonKernel.lean` (parameter arithmetic and the designed-distance comparison), `REPLAY.txt` (recorded outputs).
Python 3 standard library only; Lean 4 core only (no Mathlib).

## Replay

From the extracted directory:

```
shasum -a 256 -c SHA256SUMS
python3 -I -B -O verify_goppa_patterson_exact.py
python3 -I -B -O check_distance.py
lean -DwarningAsError=true GoppaPattersonKernel.lean
```

The checkers decide with explicit comparisons (no `assert`), so running under `-O` does not remove any check.
