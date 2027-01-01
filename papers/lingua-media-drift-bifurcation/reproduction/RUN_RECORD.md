# Verification for 1.0.3 · 15 December 2026

Lean 4.35.0 checked the auxiliary results with warnings treated as errors. Python gave identical output with and without optimization. SHA256SUMS covers every file except itself.

### verify_eigenmode_v3.py

    EIGENMODE_V3_VERIFIED gates=6/6 sbm_16_recovery=OK w4_modes=4 boundary_zero_media=OK heterogeneous_derivatives=OK

### verify_lingua.py

    LINGUA_CERT_PASS: Eq14_err=0.1602 verified, cusp |f|,|f'|<1e-14, SBM M_split exact

### verify_lingua_v2.py

    LINGUA_MEDIA_VERIFIED grid_nonzero=32 m0=0.640498925 disc_m1=0.160249 cusp_pts=10 sbm_cases=16
