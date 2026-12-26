# Run Record (1.0.1)

- Target preprint: Y. Pull and A. Ramdas, *Gaffke likelihood ratio test and universal inference*, arXiv:2612.37368v1 (2026).
- Concept DOI: `10.5281/zenodo.25615609` (prior v1.0.0: `10.5281/zenodo.25615610`).
- Exact Python verifier: `evidence/verify_gaffke_test_targeted_split.py`
  - Standard mode (`-I -S -B -W error`): `STATUS=PASS_ALL`, checksum `351e14825638e84b`, exit code `0`.
  - Optimized mode (`-I -S -B -O -W error`): `STATUS=PASS_ALL`, checksum `351e14825638e84b`, exit code `0`, byte-identical stdout.
  - Negative controls (`--negative 1`, `--negative 2`, `--negative 3`): all exit code `1`.
- ISO C99 verifier: `evidence/verify_gaffke_test_targeted_split_c99.c` compiled and verified in pure integer arithmetic (`-std=c99 -O2 -Wall -Wextra -Werror`), matching checksum `351e14825638e84b`.
- Lean 4.35 file: `evidence/gaffke_test_targeted_split_proof.lean` (12 theorems, 0 `sorryAx`, checked externally; not recompiled in this VM).
- Integrity: all package entries are verified by `SHA256SUMS`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25629248
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
