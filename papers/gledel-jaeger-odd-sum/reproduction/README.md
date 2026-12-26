# The odd-sum case of the Gledel–Jäger conjecture on the metric dimension of K_a □ K_b □ K_c · proofs, certificates and Lean files

Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea · version 1.0.3 · 13 December 2026

https://www.transoperability.com/ · https://www.transoperability.org/

Keywords include B2AGI, Transoperability, Theory of Transoperability, ToT.

Run python3 -I -B crosscheck/step3_collision_check.py and compare the output with crosscheck/step3_collision_expected.txt. RUN_RECORD.md is historical. The Lean files and certificate index are unchanged from 1.0.2. No fresh full replay is claimed for this edition.

The paper is in [paper/main.pdf](paper/main.pdf). Its verification map identifies the argument from the mathematical statements to the files below. This bundle uses Python 3.11 or newer, a C compiler, and Lean/Lake. The file lean-toolchain pins Lean 4.35.0 (install with elan; `lake` must be on PATH, e.g. `export PATH="$HOME/.elan/bin:$PATH"`). The Lean project uses the core library only.

## Start here

Run the following in the root of the unpacked archive.

    shasum -a 256 -c SHA256SUMS
    python3 -B verify.py quick

Without Lean, `python3 -B verify.py smoke` runs the same small DRAT replay and the positive controls.

Systems with GNU coreutils can use sha256sum -c SHA256SUMS for the file check.

The quick command builds Lean from the supplied sources, prints the central statement and the axiom reports, regenerates a small CNF and replays its DRAT certificate. The first Lean build took about 40 seconds on the packaging machine. The small DRAT refutation uses the board (3,3,4) and a four-question budget. Two five-question models for the same board are separately checked against every generated clause (encodings A and B) and against the actual reply vectors on all 36 secrets. See [SOURCE_STATUS.md](SOURCE_STATUS.md) for the FCT proceedings comparison.

| Paper claim | Evidence in this bundle |
| --- | --- |
| There exists a resolving list of at most eleven questions on each of the eight boards | Already Gledel–Jäger Theorem 14 (3a ≥ b+c). Independent check: the solver-independent model in [Statement.lean](GJReview/Statement.lean) and the Lean theorem GJReview.eight_upper_bounds in [UpperBounds.lean](GJReview/UpperBounds.lean). The proposition includes legality of all queries and separation of all different legal secrets. Its axiom report lists propext and Quot.sound. |
| Ten questions do not suffice on each board (new for the four boards with s = 22) | The two encoders, the paper's hand argument for encoding and symmetry, and the DRAT checker. The original CNF and proof pairs are in the certificate companion, not in this bundle. One complete certificate is included: the (3,3,4) four-question refutation in `smoke/`, checked end to end by `verify.py smoke`. Encoders against brute force: `crosscheck/encoders_vs_bruteforce.py`. |
| General lower bound for odd sums (Theorem 2) | The whole proof is checked in Lean: theorem GJReview.OddFull.odd_lower in [OddFull.lean](GJReview/OddFull.lean) (every resolving list for positive a, b, c with s odd and s ≥ 5 has length at least ⌊s/2⌋); its axiom report lists propext, Classical.choice and Quot.sound. [OddCollision.lean](GJReview/OddCollision.lean) is the earlier check of the four collisions alone. [Bridge.lean](GJReview/Bridge.lean) links `Resolves` to the Hamming distance and states the bound for the metric dimension (`GJReview.Bridge.odd_metric_dim`). Exhaustive small-case check: `crosscheck/small_cases_audit.py`. |

## Replay the eight finite refutations

The companion consists of directories A and B and the manifest. Place both directories under certificates/ or pass their common parent with --cert-dir. Use the exact artifact paths and sizes in [certificates.json](certificates.json). The eight CNF/DRAT pairs occupy 9,946,626,402 bytes. The checks can be run one triple at a time.

    python3 -B verify.py encoding
    python3 -B verify.py hash --cert-dir /path/to/companion
    python3 -B verify.py drat --cert-dir /path/to/companion --case 6_7_10

The encoding command compares byte-level hashes with the historic DIMACS inputs. The hash command compares the transferred files with the manifest. The drat command checks both input hashes and requires the checker's s VERIFIED verdict. Without --case it checks all eight sequentially. Archived verdicts and timings are in logs/. The older full checks range from about three minutes to three and a half hours per case. Replaying a certificate validates its formula; the paper and [ENCODING.md](ENCODING.md) link the formula to the mathematical claim.

### LRAT route (verified checker)

    ./drat-trim F.cnf F.drat -L F.lrat      # drat-trim built from vendor/ (see verify.py)
    cake_lpr F.cnf F.lrat                    # cake_lpr source commit 033aad53

The verdict is the output line `s VERIFIED UNSAT`; cake_lpr exits with code 0 also when it rejects. The eight archived runs are in `logs/cake_lpr_20261126/` (LRAT files 0.13–4.13 GB, peak memory about 12.9 GB); `logs/cake_lpr_negative_smoke_20261126.md` shows three unsound LRAT mutants of the small proof being rejected.

`RUN_RECORD.md` is the only file not listed in `SHA256SUMS`: it records the fresh-unpack check of the archive that contains it.

The DRAT checker source is vendored from drat-trim commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985. Its licence is in vendor/drat-trim/LICENSE. The two generators reproduce the historical clause order without requiring a SAT solver.

The unchanged large proof files are in the [companion dataset](https://doi.org/10.5281/zenodo.24553510).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141038
