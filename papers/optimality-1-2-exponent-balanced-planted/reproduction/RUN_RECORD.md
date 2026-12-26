# Build and Verification Record — Version 1.0.0

- **Date:** 2026-12-24
- **PDF:** `paper/main.pdf` (compiled with `pdflatex`, 2 passes)
- **Independent Exact Checker:** `python3 -I -B scripts/check_independent_tracking_barrier.py` -> `CHECKS 19/19`, `RESULT OK`; `--mutate 1..5` all exited with code 1.
- **Scalar/Diagonal Verifiers:**
  - `python3 -I -B scripts/verify_tracking_oco_bound.py` -> `CHECKS_PASSED=60/60`, `STATUS=PASS_ALL`
  - `python3 -I -B -O scripts/verify_tracking_oco_bound.py` -> `CHECKS_PASSED=60/60`, `STATUS=PASS_ALL`
  - `cc -std=c99 -O2 -Wall -Wextra -Werror` `scripts/verify_tracking_oco_bound.c` -> `CHECKS_PASSED=60/60`, `STATUS=PASS_ALL`
- **Lean 4 File:** `lean/HazanTrackingOcoReductionBarrier.lean` (Pure `Init`, scalar identities only; Lean 4 CLI not installed in this build environment).
- **Pre-Abstract Header Gate & Public Leak Scan:** Verified clean (zero internal identifiers, zero `-rc` suffix on p. 1).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25596745
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Version 1.0.1 (2026-12-24)
- Applied all post-release review fixes (`10.5281/zenodo.25596745` -> Concept DOI `10.5281/zenodo.25596744`): `k_act <= k` scope and exact diverging ratio, Example/worked-example normalization (`H = M I_d`, `c_1 = c_2 = 1`), Remark Gram matrix (`P = A A^T / n`), Theorem 2 runtime/input/deterministic acceptance wording, Lemma A.1 `p > s` condition & `beta -> 1/2^-` optimality framing, strict CLI exit code 2 in both Python verifiers, and `thm15`--`thm16` Table 1 note.
- Paper PDF: `paper/main.pdf` (6 pages A4, 365788 bytes, SHA-256 `486efeba4578366f59300b64c70110bcd28bef9edf7428b24b51a007a32662b9`; `pdflatex` 2 passes, 0 warnings, 0 errors, 1 inherited Table 1 overfull 51.4pt).
- Pre-Abstract Header Gate: `PRE_ABSTRACT_GATE=PASS` (10 lines, all required tokens count=1, `-rc` count=0).
- `scripts/check_independent_tracking_barrier.py` (`-I -B` vs `-I -B -O`): `CHECKS 19/19`, `RESULT OK`, stdout SHA-256 `b452dd499db16d590732dc238dd847bec5c7fab923a04d0e17bcbd6eb82e8a0a`; `--mutate 1..5`: 5/5 exit 1; invalid CLI args (`--bogus`, `--mutate 99`, `--mutate x`, `--negative 1`): 4/4 exit 2.
- `scripts/verify_tracking_oco_bound.py` (`-I -B` vs `-I -B -O`) and `scripts/verify_tracking_oco_bound.c` (`gcc -std=c99 -O2 -Wall -Wextra -Werror`): bit-identical `CHECKS_PASSED=60/60`, `FNV1A_64=6d6200678b1278e5`, `STATUS=PASS_ALL`, stdout SHA-256 `2afba4302927158ae2f2f23b661f0b034cbf510a27301672c4f777796560d99b`; `--negative 1`: exit 1; invalid CLI args (`--bogus`, `--negative 99`, `--mutate 1`): 3/3 exit 2.
- Leak scan: `LEAK_SCAN=PASS`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25609967
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
