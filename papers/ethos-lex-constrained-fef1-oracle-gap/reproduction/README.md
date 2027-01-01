# Decoupled FEF1 and phase boundaries under approximate oracles

Version: 1.0.17 (January 1, 2027)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326
www.transoperability.com

- `paper/main.pdf` — revised manuscript (v1.0.17, 27 pages, A4).
- `paper/main.tex` — LaTeX source.
- `verification/verify_fef1_universal_v103.py` — exact integer/`Fraction` verifier (v1.0.3; final line also prints `elapsed_ms`).
- `verification/verify_fef1_general_eta_and_multiagent_v104.py` — exact integer/`Fraction` verifier (v1.0.4).
- `verification/verify_fef1_multiagent_sep_and_het_tightness_v105.py` — exact integer/`Fraction` verifier (v1.0.5, no floating-point or assert).
- `verification/verify_fef1_multiagent_eta_window_v106.py` — exact integer/`Fraction` verifier (v1.0.6, no floating-point or assert).
- `verification/verify_fef1_threshold_and_target_tightness_v107.py` — exact integer/`Fraction` verifier (v1.0.7, no floating-point or assert).
- `verification/verify_fef1_m6n_and_beta_phase_v108.py` — exact integer/`Fraction` verifier (v1.0.8, no floating-point or assert).
- `verification/verify_fef1_beta_necessity_v109.py` — exact integer/`Fraction` verifier (v1.0.9, no floating-point or assert).
- `verification/verify_fef1_spread_vs_fefx_v110.py` — exact integer/`Fraction` verifier (v1.0.10, no floating-point or assert).
- `verification/verify_fef1_het_beta_eta_v111.py` — exact integer/`Fraction` verifier (v1.0.11, no floating-point or assert).
- `verification/verify_fef1_multiplier_tightness_and_agent_spread_v112.py` — exact integer/`Fraction` verifier (v1.0.12, no floating-point or assert).
- `verification/verify_fef1_budget_multiplier_and_agent_fef1_sep_v113.py` — exact integer/`Fraction` verifier (v1.0.13, no floating-point or assert).
- `verification/verify_fef1_multiagent_proper_fefx_threshold_v114.py` — exact integer/`Fraction` verifier (v1.0.14, no floating-point or assert).
- `CHANGELOG.md` — release notes.
- `CITATION.cff` — citation metadata.
- `SHA256SUMS` — SHA-256 manifest.

## Replay

```bash
sha256sum -c SHA256SUMS
python3 -I -B -O verification/verify_fef1_universal_v103.py
python3 -I -B -O verification/verify_fef1_general_eta_and_multiagent_v104.py
python3 -I -B -O verification/verify_fef1_multiagent_sep_and_het_tightness_v105.py
python3 -I -B -O verification/verify_fef1_multiagent_eta_window_v106.py
python3 -I -B -O verification/verify_fef1_threshold_and_target_tightness_v107.py
python3 -I -B -O verification/verify_fef1_m6n_and_beta_phase_v108.py
python3 -I -B -O verification/verify_fef1_beta_necessity_v109.py
python3 -I -B -O verification/verify_fef1_spread_vs_fefx_v110.py
python3 -I -B -O verification/verify_fef1_het_beta_eta_v111.py
python3 -I -B -O verification/verify_fef1_multiplier_tightness_and_agent_spread_v112.py
python3 -I -B -O verification/verify_fef1_budget_multiplier_and_agent_fef1_sep_v113.py
python3 -I -B -O verification/verify_fef1_multiagent_proper_fefx_threshold_v114.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25852241

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 247330 bytes, SHA-256 ea173e1bafcde4e0ca3482b7abd55aec94608a8ac0f14df6a78b66bfcebed316. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
