# Verification Run Record

- **Version:** `1.0.5` (repair candidate for v1.0.4 review pack, 2026-12-26)
- **Verifier:** `verification/verify_mod81_refute.py` (SHA-256 `5649837cfaf54d64bcee57fe303f2072f142bdf0209a648a4c11a694231ebc16`; Python 3.9+ / 3.12+ standard library only, read-only, zero floats, zero assertions, zero `eval`/`exec`).
- **Dual-mode execution:** `python3 -I -S -B -W error` and `python3 -I -S -B -W error -O` both exited with `rc=0`, `stderr=0B`, `DIFF=0B`, `EDIFF=0B`.
- **Checks passed:** `430/430`
- **Stdout SHA-256:** `2380f9d648c1d0f36ba4a87b5720db936500e3c4b181b0776e2bbcd843936562` (byte-identical to v1.0.4)
- **Key certified outputs:**
  - `MISMATCHES_0_199: [(123, 3, 4), (125, 3, 4)]`
  - `EXC3_CANCELS_0_999: 0`
  - `EXC4_DROPS_TO_3_MOD81_0_999: [(123, 41, 4, 1), (125, 41, 4, 1), (366, 122, 5, 2), (368, 122, 5, 2), (852, 284, 4, 2), (854, 284, 4, 2)]`
  - `FULL_MISMATCHES_0_999_COUNT: 18`
  - `FULL_DROPS_TO_3_0_999: [(123, 3, 4), (125, 3, 4), (366, 3, 5), (368, 3, 5), (852, 3, 4), (854, 3, 4)]`
  - `FULL_DROPS_ABOVE_3_0_999: [(609, 4, 5), (611, 4, 5)]`
  - `FULL_RISES_0_999: [(204, 5, 4), (206, 5, 4), (367, 6, 5), (369, 5, 4), (447, 7, 5), (449, 6, 5), (690, 6, 5), (692, 9, 5), (933, 5, 4), (935, 5, 4)]`
  - `M41_BLOCK_123_125_V3: [3, 4, 3]`
  - `M41_BLOCK_123_125_MOD81: [27, 0, 27]`
  - `M41_BLOCK_123_125_MOD729: [351, 567, 594]`
  - `M68_BLOCK_204_206_V3: [5, 4, 5]`
- **Built-in negative mutation controls (`--negative`):** `NEGATIVE_CONTROL_1 (coeff_-27_to_-54): 364/430 CAUGHT=True`, `NEGATIVE_CONTROL_2 (shift_k-5_to_k-6): 366/430 CAUGHT=True`, `NEGATIVE_CONTROL_3 (expect_609_4_5_to_609_6_5): 429/430 CAUGHT=True` — `NEGATIVE_CONTROLS_CAUGHT: 3/3`, exits `rc=1`.
- **Unknown argument control (`--bogus`):** prints usage to `stderr` and exits `rc=2`.

## Release history

- `1.0.2` (2026-12-22): https://doi.org/10.5281/zenodo.25553233
- `1.0.3` (2026-12-24): https://doi.org/10.5281/zenodo.25603547
- `1.0.4` (2026-12-25): https://doi.org/10.5281/zenodo.25632162
- `1.0.5` (2026-12-26): repair candidate (`EXTERNAL_RELEASE: candidate at submission (released as 1.0.5)`, concept DOI https://doi.org/10.5281/zenodo.25405105). Compiled with `pdflatex` (3 passes) from `paper/main.tex` with `paper/fig_mod81_refute.pdf`.

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25639427
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
