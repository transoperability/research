# Mastermind size-one memory: published-table witnesses

## Claims and Proof Files

| Claim | Evidence location | Verification reference |
|---|---|---|
| Size-one strategies exist matching Jager and Peczarski (2015) Section 6 cases (`8 / 8` cases) | `tables/eight/` | `verify/verify_all.py`, `verify/jp_published_values.csv` |
| Size-one strategies exist attaining every entry in Jager and Peczarski (2009) Table 1 (`54 / 54` cases) | `tables/bw_2009/` | `verify/verify_all.py`, `verify/jp_published_values.csv` |
| Size-one black-peg strategies exist matching or below Jager and Peczarski (2011) Table 1 for 10 boards, including `(5, 5)` at `worst = 8` | `tables/bp_2011/` (`(4, 9)`, `(4, 10)`, `(6, 5)` listed pending in `tables/bp_2011/SOURCES.md`) | `verify/verify_all.py`, `verify/jp_published_values.csv` |
| Size-one two-colour black-peg strategies exist for `p = 5..14` | `tables/binary/`, `tables/binary/SOURCES.md` | `verify/verify_all.py`, `verify/jp_published_values.csv` |
| Size-one `bw (4, 6)` tables achieve `sum = 5625` (`worst = 6`) and `sum = 5626` (`worst = 5`) | `tables/average/`, `tables/average/SOURCES.md` | `verify/verify_all.py`, `verify/jp_published_values.csv` |
| No size-one `bw (4, 4)` strategy exists with first guess `0123` and `k = 4` | `unsat/unsat_proofs.zip`, `unsat/encode_mm_mem1.py`, `unsat/ENCODING_SPEC.md` | `unsat/README.md` (`drat-trim` -> `s VERIFIED`) |

## Directory Structure

- `tables/eight/`: 8 JSON strategy tables (`b (4,3)`, `b (4,4)`, `b (5,2)`, `b (5,3)`, `b (6,2)`, `bw (3,6)`, `bw (4,4)`, `bw (4,6)`).
- `tables/bw_2009/`: 54 JSON strategy tables covering Jager and Peczarski (2009) Table 1.
- `tables/bp_2011/`: 10 JSON strategy tables covering Jager and Peczarski (2011) Table 1 entries (`tables/bp_2011/SOURCES.md`).
- `tables/binary/`: 13 JSON strategy tables for `c = 2`, `p = 5..14` (`tables/binary/SOURCES.md`).
- `tables/average/`: `standard-5625.json` and `standard-5626.json` (`tables/average/SOURCES.md`).
- `verify/check_table.py`: independent table checker (reads only a strategy JSON).
- `verify/jp_published_values.csv`: Jager and Peczarski (2009, 2011, 2015) bounds with paper and page citations.
- `verify/verify_all.py`: script invoking `verify/check_table.py` on every JSON file under `tables/` and comparing against `verify/jp_published_values.csv`.
- `unsat/`: `encode_mm_mem1.py`, `ENCODING_SPEC.md`, `README.md`, and `unsat_proofs.zip`.
- `SHA256SUMS`: SHA-256 digests of repository files.

## One-Command Verification

```sh
shasum -a 256 -c SHA256SUMS && python3 verify/verify_all.py
```
