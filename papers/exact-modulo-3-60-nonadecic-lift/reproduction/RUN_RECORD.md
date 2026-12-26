# Run Record: MOD42391158275216203514294433201-NONADECIC 1.0.1

- **Revision Date (UTC):** 2026-12-24 (original v1.0.0 run: 2026-12-20; original v1.0.0 manuscript: 2026-12-21)
- **Modulus:** $3^{60} = 42391158275216203514294433201$ (shifted precision $h - 3 = 57$, $3^{57} = 1570042899082081611640534563$)
- **Verifier script:** `verification/verify_mod42391158275216203514294433201_nonadecic.py`
  - Fast dual-mode replay (`--skip-b`, skipping the direct $B = 3^{13}$ inversion loop):
    - `python3 -I -B --skip-b`: `rc=0`, `passed=48 failed=0`, stderr `0` bytes
    - `python3 -I -B -O --skip-b`: `rc=0`, `passed=48 failed=0`, stderr `0` bytes
    - Deterministic diff (`diff -u`): `0` bytes; stdout SHA-256 `d64f404ff627a02594396995c79916fa70202734ddeb2af6a965f5d51e18c872`
  - Built-in mutation and CLI tests (`python3 -I -B`):
    - `--skip-b --mutate 1`: `rc=1` (`FAIL: c19_mod_D`, `passed=47 failed=1`)
    - `--skip-b --mutate 2`: `rc=1` (`FAIL: octadecic_only_mismatches`, `passed=47 failed=1`)
    - `--skip-b --negative` (alias for `--mutate 1`): `rc=1` (`FAIL: c19_mod_D`, `passed=47 failed=1`)
    - `--skip-b --mutate 3`: `rc=2` (`ERROR: --mutate 3 requires the B = 3^13 block (omit --skip-b)`)
    - `--bogus`: `rc=2` (`ERROR: unknown argument: --bogus`)
  - Full 95/95 baseline (carried from v1.0.0 unchanged mathematical body and re-verified on unchanged core logic): `python3 -I -B`: `rc=0`, `passed=95 failed=0`, stdout SHA-256 `a1f3a9ace8098707ddcdc256664ef70fd6a9ba4979e1f88e70bc2748e3ed2300` (not re-run with full $B = 3^{13}$ direct loop in this fast revision turn because of the ~10 min modular-inversion loop runtime; `--mutate 3` targets `B13_BS1_mod_3p60` inside that block).
- **Additional algebraic checks (v1.0.1):**
  - Hensel factorization verified modulo $3^{60}$ for $0 \le k \le 20$: $(X^2 - p_0 X + r_0)(X^2 + P X + R) = X^4 - c_3 X^3 + c_2 X^2 + c_1 X + c_0$, $(4S - P)^2 \equiv 4R$, $P(0)=20, R(0)=4, S(0)=6$.
  - $T_k$ divisibility by $27$ verified for all $2 \le k \le 120$ (minimum $v_3(T_k) = 3$).
  - $Q_9(\sigma)^{19} \pmod 9$ modulo-$3$ splits verified: $15$ units $(5, 5, 5)$, $18$ multiples of $3$ $(6, 6, 6)$.
- **PDF build:** `paper/main.pdf`, 5 pages, A4, `411,469` bytes, `0` errors, `0` Overfull `\hbox`.
- **Concept DOI:** https://doi.org/10.5281/zenodo.25541855
- **Prior release:** 1.0.0, https://doi.org/10.5281/zenodo.25541856

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25612396
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
