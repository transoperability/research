# Run Record

- Package: `MOD58149737003040059690390169-HEPTADECIC`
- Version: `1.0.1` (candidate revision addressing all 8 must-fix items from v1.0.0 review)
- Prior released version: `1.0.0`, https://doi.org/10.5281/zenodo.25542479 (PDF 86,791 bytes, SHA-256 `aec4212fcd4a14c5024ae4f523692bfe0e70e5c00f3df216228300dd4887dd90`)
- Concept DOI: https://doi.org/10.5281/zenodo.25542478
- Date: `2026-12-24`
- Verifier: `verification/verify_mod58149737003040059690390169_heptadecic.py`
- Dual-mode check: `python3 -I -B` vs `python3 -I -B -O` → `passed=82 failed=0`, exit `0`, 0-byte stderr, 0-byte diff
- Stdout SHA-256: `4cec29c3aaa6fcb8c8fd331a475aaf3ca881b31567e5cac1356e22e69f17eae2`
- Runtime: `real 0m19.786s`, `user 0m19.736s` (standard run in Linux VM; ~20--60 s typical depending on CPU load)
- Negative / mutation checks:
  - `--mutate 1` (`c17_u3` got=1, expected=2): `rc=1 | passed=81 failed=1`
  - `--mutate 2` (`hexadecic_only_mismatches` got=45, expected=44): `rc=1 | passed=81 failed=1`
  - `--mutate 3` (`B12_BS1_minus_B2e2_mod_3p56` got=0, expected=1): `rc=1 | passed=81 failed=1`
  - `--negative` (default 1, `c17_u3`): `rc=1 | passed=81 failed=1`
  - `--bogus` (invalid flag): `rc=2` (usage message to stderr)
- PDF build: `paper/main.pdf`, 5 pages (A4), 354,957 bytes, SHA-256 `43affc27e7cab52a17fb82485b4f68b5cac60ba084ef20179b198c74f3c9f572`, 0 errors, 0 Overfull/Underfull `\hbox`
- Metadata note: v1.0.0 Zenodo deposit `metadata.title` carried an unsubstantiated subtitle (`": Q9(σ)^(17) Gap Persistence and B = 3^(9) Stability"`). This revision uses only the unsubtitled manuscript title; Zenodo live metadata update is flagged for the release steward.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25612739
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
