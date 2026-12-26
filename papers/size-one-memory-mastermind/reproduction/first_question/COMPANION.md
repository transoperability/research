# Fixed-opening refutation companion

This CNF/DRAT pair concerns black-white (4,4), budget four, and the deterministic newest-pair policy with fixed opening 0123. The paper uses the one-based label 1234 for the same opening. See [the encoding specification](ENCODING_SPEC.md). The unrestricted-memory result in §3 is checked separately by `unbounded_minimax.py`.

The original archive `size-one-memory-mastermind-1.0.0-drat-companion.zip` is available from [Zenodo version 1.0.0](https://doi.org/10.5281/zenodo.24558404). The upload set for version 1.0.1 names the same archive `size-one-memory-mastermind-1.0.1-drat-companion.zip`. Either name contains the two files below with the same SHA-256 digests.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| bw44_0123_k4.cnf | 105492304 | ddcf53cf81b3389d8ae4f74b4d4184fd4c897f626ad5915f0a039e9a5a0e511e |
| bw44_0123_k4.drat | 91556653 | ddd8ff60cdcb756a736165b1ff4e90483538077711f71026b852b4bbddb69329 |

From the archive root, use a fresh directory and the included checker source, from drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`.

```sh
mkdir proof-replay
unzip /path/to/downloaded-drat-companion.zip -d proof-replay
cc -O2 first_question/vendor/drat-trim.c -o proof-replay/drat-trim
shasum -a 256 proof-replay/bw44_0123_k4.cnf proof-replay/bw44_0123_k4.drat
proof-replay/drat-trim proof-replay/bw44_0123_k4.cnf proof-replay/bw44_0123_k4.drat
```

Expect `s VERIFIED`. To regenerate the formula use `python3 first_question/encode_mm_mem1.py encode --p 4 --c 4 --kind bw --k 4 --first 0123 --cnf proof-replay/rebuilt.cnf`, then compare the hash against the original. The two feasible controls can be checked with `python3 published_tables/verify/check_table.py first_question/table_0012_k4.json` and the corresponding command for `table_0123_k5.json`.
