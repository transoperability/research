# cake_lpr negative controls with well-formed but unsound LRAT (26 November 2026)

Input: smoke/3_3_4.cnf and smoke/3_3_4.drat of this bundle (board (3,3,4), four questions).
Commands: cc -O2 -D_GNU_SOURCE vendor/drat-trim/drat-trim.c -o drat-trim; ./drat-trim smoke/3_3_4.cnf smoke/3_3_4.drat -L smoke.lrat; cake_lpr smoke/3_3_4.cnf <file>.lrat
cake_lpr binary: source commit 033aad53, macOS arm64 build, SHA-256 a5a27cda548063aae0fe32ea159b43d8a21fe42a3e09f38e788afd259c0ce4e0 (a different build from the one recorded in cake_lpr_20261126/; same source commit).
smoke.lrat SHA-256 3de5228add4ee66d9d1f9a80734cf3285dfa776f09fd34aa9ccb812641418c9e, 1034 lines.

Each mutant changes only the line `7592 -40 29 0 70 75 0` (a derived clause with its two hints). The verdict is the output line `s VERIFIED UNSAT`; cake_lpr exits with code 0 also when it rejects.

| file | change | cake_lpr output (first line) | accepted |
|---|---|---|---|
| smoke.lrat | none (original) | `s VERIFIED UNSAT` | yes |
| mut_hint.lrat | hint 75 replaced by 76 (a deleted clause) | `c Checking failed at line: 1. Reason: clause index unavailable: 76` | no |
| mut_lit.lrat | derived literal 29 replaced by 30 | `c Checking failed at line: 1. Reason: clause index has no reduction sequence: 7578` | no |
| mut_drop.lrat | hint 75 removed | `c Checking failed at line: 1. Reason: clause index has no reduction sequence: 7578` | no |
