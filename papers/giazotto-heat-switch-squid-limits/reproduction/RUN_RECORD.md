# Run Record (1.0.1)

- Target preprint: Francesco Giazotto, *Complementary photonic heat switches beyond the Foster bound*, arXiv:2612.33485v1 [cond-mat.supr-con] (20 Dec 2026).
- Concept DOI: `10.5281/zenodo.25615709`; Previous version (v1.0.0): `10.5281/zenodo.25615710`.
- Exact verifier: `evidence/verify_giazotto_heat_switch.py` (SHA-256 `b7438dc6fe34618544bc2daeb306260258f783a6c3db9f5c16a69ba1eb88caef`, unchanged from v1.0.0)
  - Standard mode (`-I -S -B -W error`): `17/17 PASS`, `VERDICT: ALL_PASS`, exit code `0`, 0 stderr.
  - Optimized mode (`-I -S -B -O -W error`): `17/17 PASS`, `VERDICT: ALL_PASS`, exit code `0`, 0 stderr, byte-identical stdout (0-byte diff).
  - Negative control (`--negative`): exit code `1`.
  - Mutation checks (`--mutate 1..4`): exit code `1`.
  - Invalid mutate ID guard (`--mutate 5`): exit code `1`.
- Legacy verifier label note: `G07_T3` prints `Eq. F1` (arXiv v1 Eq. (54)) and `G10_T3` prints `true d_eff` (zero-circulating-current curvature ratio, physical for $\beta_L < \beta_L^*(d)$).
- Lean file (`evidence/GiazottoHeatSwitch.lean`): not recompiled in this environment (no local Lean binary).
- Integrity: all package entries are verified by root `SHA256SUMS`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25631401
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
