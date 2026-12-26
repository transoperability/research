# Independent SAT + DRAT Certificate for Black-White `(4, 4)` Size-One Memory Mastermind

**Date:** `2026-11-14` (KST)  

---

## 1. Statement Verified

For black-white Mastermind with $p = 4$ pegs and $c = 4$ colours ($256$ secrets, final winning guess counted):

1. **UNSAT claim (target):** With fixed opening guess `0123` (four distinct colours) and size-one deterministic memory $g(q, a)$, **no strategy wins all $256$ secrets in $k \le 4$ guesses.**  
   - Checked via independent standalone CNF encoder [`encode_mm_mem1.py`](encode_mm_mem1.py) (zero peer-code imports; specification in [`ENCODING_SPEC.md`](ENCODING_SPEC.md)), solved by **CaDiCaL 3.0.1** (`exit 20`, UNSAT), and independently verified from the binary DRAT proof [`bw44_0123_k4.drat`](bw44_0123_k4.drat) by **`drat-trim`** (`s VERIFIED`).
2. **Positive control (a):** With the identical encoding, opening guess `0012` (two repeated colours) and $k = 4$ is **SAT** (`exit 10`). Decoded strategy table [`table_0012_k4.json`](table_0012_k4.json) passes independent replay via `published_tables/verify/check_table.py`:
   - `256 secrets, worst=4 (k=4), distribution={1: 1, 2: 7, 3: 11, 4: 237}, avg=3.8906`.
3. **Positive control (b):** With the identical encoding, opening guess `0123` and $k = 5$ is **SAT** (`exit 10`). Decoded strategy table [`table_0123_k5.json`](table_0123_k5.json) passes independent replay via `check_table.py`:
   - `256 secrets, worst=5 (k=5), distribution={1: 1, 2: 11, 3: 54, 4: 135, 5: 55}, avg=3.9062`.

---

## 2. Solver and Checker Versions

- **SAT solver:** CaDiCaL `3.0.1` (`arminbiere/cadical`, commit `c60730422e758ef1cebe7aeddf2dda31c996bf04`), built from source with `g++`.
- **DRAT checker:** `drat-trim` (`marijnheule/drat-trim`, commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`), built from source with `gcc`.
- **Independent strategy checker:** `published_tables/verify/check_table.py` (from the archive root).

---

## 3. Artifacts, Sizes, and SHA-256 Checksums

| File | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `encode_mm_mem1.py` | 13,587 | `947a8307f5141479d282ab737fc0d288327300be26cb1fd3540c78fdd36558a4` | Standalone CNF encoder & decoder |
| `ENCODING_SPEC.md` | 6,040 | *(see `SHA256SUMS.txt`)* | Plain-language spec of variables & clauses |
| `bw44_0123_k4.cnf` | 105,492,304 | `ddcf53cf81b3389d8ae4f74b4d4184fd4c897f626ad5915f0a039e9a5a0e511e` | DIMACS CNF (`62,794` vars, `2,196,172` clauses) |
| `bw44_0123_k4.drat` | 91,556,653 | `ddd8ff60cdcb756a736165b1ff4e90483538077711f71026b852b4bbddb69329` | CaDiCaL binary DRAT proof (`exit 20`) |
| `bw44_0123_k4.cadical.log` | 20,520 | `f169abb47f1fbcc398baa6fb1a51bd78523af04fa6c6c2aee8d3dcf6928d6cc7` | CaDiCaL log (`13.45s` process / `16.27s` real) |
| `bw44_0123_k4.drat_trim.log` | 470 | `5f2f03e41a65ca848e954f8d198cea5db46ca6acf4a4c42be425b360c691638d` | `drat-trim` output (`s VERIFIED`, `98,941` core clauses, `185,225` core lemmas, `0` RAT lemmas, `12.765s`) |
| `bw44_0012_k4.cadical.log` | 433,343 | `a11ff4b8e06269d09c96d00a8282ff45cc9747cffbc5dbd041d8c15c939f19a8` | Positive control (a): `first=0012, k=4` (`s SATISFIABLE`) |
| `table_0012_k4.json` | 51,457 | `589b0e243493eac5f781fc365a0b975d2f055dd2965d13e733db4ebda61f40c1` | Verified size-1 table (`first=0012, k=4`, worst=`4`) |
| `bw44_0123_k5.cadical.log` | 458,860 | `8966af3963d3453267f23f22bfbdeac12af699caf09831d16048987d4566cc69` | Positive control (b): `first=0123, k=5` (`s SATISFIABLE`) |
| `table_0123_k5.json` | 49,234 | `c99375de4ad05bf18028629ae4b7ff7c12639e22cf00a28f0283208c2f9e5fb0` | Verified size-1 table (`first=0123, k=5`, worst=`5`) |

All checksums are recorded in [`SHA256SUMS.txt`](SHA256SUMS.txt).

---

## 4. Reproduction Commands

```bash
# Verify UNSAT proof directly against CNF
drat-trim bw44_0123_k4.cnf bw44_0123_k4.drat

# Run from first_question/; scratch files go to work/
mkdir -p work

# Re-generate CNF and solve from scratch
python3 encode_mm_mem1.py encode --p 4 --c 4 --kind bw --k 4 --first 0123 --cnf work/bw44_0123_k4.cnf
cadical work/bw44_0123_k4.cnf work/bw44_0123_k4.drat
drat-trim work/bw44_0123_k4.cnf work/bw44_0123_k4.drat

# Reproduce and verify positive controls
python3 encode_mm_mem1.py encode --p 4 --c 4 --kind bw --k 4 --first 0012 --cnf work/bw44_0012_k4.cnf
cadical work/bw44_0012_k4.cnf > work/bw44_0012_k4.log
python3 encode_mm_mem1.py decode --p 4 --c 4 --kind bw --k 4 --first 0012 \
  --solver-out work/bw44_0012_k4.log --json-out work/table_0012_k4.json
python3 ../published_tables/verify/check_table.py work/table_0012_k4.json

python3 encode_mm_mem1.py encode --p 4 --c 4 --kind bw --k 5 --first 0123 --cnf work/bw44_0123_k5.cnf
cadical work/bw44_0123_k5.cnf > work/bw44_0123_k5.log
python3 encode_mm_mem1.py decode --p 4 --c 4 --kind bw --k 5 --first 0123 \
  --solver-out work/bw44_0123_k5.log --json-out work/table_0123_k5.json
python3 ../published_tables/verify/check_table.py work/table_0123_k5.json
```
