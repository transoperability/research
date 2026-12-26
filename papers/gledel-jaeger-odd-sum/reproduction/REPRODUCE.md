# Reproduce

| Step | Command | Needs | Time |
| --- | --- | --- | --- |
| File check | `shasum -a 256 -c SHA256SUMS` | — | seconds |
| Light check (Lean build + statements + axioms + small DRAT) | `python3 -B verify.py quick` | Python 3.11+, C compiler, Lean 4.35.0 via elan, `lake` on PATH | ~1 min |
| Light check without Lean (small DRAT end to end + positive controls) | `python3 -B verify.py smoke` | Python 3.11+, C compiler | seconds |
| Encodings | `python3 -B verify.py encoding` | Python | about a minute |
| Companion hashes | `python3 -B verify.py hash --cert-dir /path/to/companion` | companion A/B (9.9 GB) | minutes |
| One refutation | `python3 -B verify.py drat --cert-dir /path/to/companion --case 6_7_10` | companion | 3 min – 3.5 h per case |
| LRAT route, one case | `drat-trim F.cnf F.drat -L F.lrat` then `cake_lpr F.cnf F.lrat`; verdict = output line `s VERIFIED UNSAT` (not the exit code) | companion, cake_lpr (commit 033aad53), up to 4.2 GB disk and 13 GB memory | minutes per case |
| Small cases (witnesses, encoder truth tables, odd-sum exhaustive check) | `python3 -B crosscheck/small_cases_audit.py .` | Python | minutes |
| Encoders against brute force (nine smallest triples) | `python3 -B crosscheck/encoders_vs_bruteforce.py .` | Python; the SAT part needs `pip install python-sat` | seconds |
| Even-sum remark | `cc -O2 -o ./evenmap-check evenmap/evenmap.c` then `./evenmap-check a b c m 1 0` ((5,5,6): stride 4, offsets 0–3; see `evenmap/README.md`) | C compiler | seconds to hours |
| Authors' strategy files | `python3 -I crosscheck/author_strategies.py /path/to/metric-dimension-abc/strategies` | a clone of the authors' repository (GPL-3.0, not included) | seconds |

Lean 4.35.0 can be installed with `curl https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -sSf | sh -s -- -y --default-toolchain leanprover/lean4:v4.35.0`.

`quick` is a light check; it does not replay the eight large refutations. The accompanying run record is `RUN_RECORD.md`; a step not run there is SKIPPED, not PASS.
