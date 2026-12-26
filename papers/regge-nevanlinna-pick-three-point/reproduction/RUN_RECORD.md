# Run Record (1.0.1)

- **Date**: 25 December 2026
- **Verifier**: `evidence/verify_regge_pick.py`
  - SHA-256: `153bf3b0003d42ed40901faa0cf5fb789b7f5adc1eaf0d4010b9d3610deb26fa`
- **PDF**: `paper/regge_nevanlinna_pick_three_point_1.0.1.pdf`
  - SHA-256: `2759fec51b118994b60e1f9387b5c53898e9ec81fe5611db4bf5b7517609d377`

## Deterministic Dual-Mode Verification

Commands:
```bash
python3 -I -S -B -W error evidence/verify_regge_pick.py
python3 -I -S -B -O -W error evidence/verify_regge_pick.py
```

Both exited with code `0`, zero stderr, and byte-identical stdout:
```text
PASS | G0A_EXACT_DET_FOUNDATION | det_p3=1007/4320000
PASS | G0B_MUTATE_ID_STRICT_GUARD | declared=1,2,3,4 rejected_sample=0,5,6,9,-1,abc
PASS | G1A_LINEAR_PRODUCT_DISCRIMINANT_SQUARE | exploratory verified_quadruples=180
PASS | G1B_RICHARDS_MOBIUS_COLLAPSE_N2_TO_N6 | exploratory cases=n2:sq_ok,n3:sq_ok,n4_unif:sq_ok,n4_gen:sq_ok,n5:sq_ok,n6:sq_ok
PASS | G2A_PICK_3X3_EXACT_FACTORIZATION | verified_6tuples=64
PASS | G2B_EQUAL_SPACING_CLOSED_FORM_H1_H2 | h_grid=1,2,3,5 exact_match=True
PASS | G2C_EXACT_7_OVER_5_THRESHOLD_AND_VENEZIANO | crit=7/5 d3_lo(crit)=7/5 2>49/25=True
PASS | G2D_GENERAL_SHIFTED_BOUNDARY_R_QUALIFICATION | half_grid_R=2_interval=[5/4,23/10]_flat_PSD=True shift2_R=8/7_L=5/4>6/5
PASS | G2E_MIDDLE_POINT_SECANT_VS_JENSEN_PRECISION | exploratory at_(d1=1,d3=2):3/2<32/19<2
PASS | G2F_PRINTED_DET3_FACTORIZATION | exact_eq_det3fac_no_vandermonde det(2,3,5;2,4,8)=27/24500
PASS | G3A_SHIFT_INTERVALS_Q0_VS_Q1 | q0=[2661/1244,377/163] q1=[151/70,209/90] submatrices_strictly_contain=True
PASS | G3B_WITNESS_A_Q0_PASS_Q1_FAIL | M4=43/20 q0_PD=True conc=True det_q1=-31/17280000
PASS | G3C_WITNESS_B_Q1_PASS_Q0_FAIL | M4=58/25 q1_PD=True det_q0=-163183/13230000000000
PASS | G3D_WITNESS_C_BOTH_PASS_CONCAVITY_FAILS | M4=231/100 q0_PD=True q1_PD=True conc_fail=True
PASS | G3E_THM5_INTEGER_CROSSCHECK | scale_84000_and_6000_exact_match=True
PASS | G4A_PDG_CENTRAL_MULTI_SHIFT_AUDIT | exploratory q=3/5,1,2,3:NEG q=4:POS
PASS | G4B_PDG_Q3_CENTRAL_AND_1SIGMA_FLOORS | exploratory central=1343913/514750 1sigma=4913/2000
PASS | G4C_BACKWARD_RHO770_FLOOR_Q_3_5 | exploratory M1_min=28713/67840 fHyp=0 det=0
PASS | G4D_VENEZIANO_INTEGER_SHIFT_PSD | p={1,4,9,16,25} q0(5x5)=PD q1(4x4)=PD q4(3x3)=PD
PASS | G4E_NONANALYTIC_KINK_REJECTION | conc=True det4=-17/15120000
PASS | G5A_LOCAL_GLOBAL_4NODE_OBSTRUCTION | origin_included_strict_concave=True proper_minors_pos=14/14 det4=-114253/1938591586713600
PASS | G6A_VERIFIER_SCOPE_METADATA | target=arXiv:2612.35453v1 version=1.0.1
SUMMARY | 22/22 ALL_PASS | RC=0
```

## Negative & Mutation Checks

- `python3 -I -S -B -W error evidence/verify_regge_pick.py --negative`: exit `1` (`SUMMARY | 0/4 FAILED | RC=1`)
- `--mutate 1`: exit `1` (`SUMMARY | 21/22 FAILED | RC=1`)
- `--mutate 2`: exit `1` (`SUMMARY | 21/22 FAILED | RC=1`)
- `--mutate 3`: exit `1` (`SUMMARY | 21/22 FAILED | RC=1`, input shifted into `I_{q=1}`)
- `--mutate 4`: exit `1` (`SUMMARY | 20/22 FAILED | RC=1`, input `M_6` raised above `q=3` floor)
- `--mutate 5`: exit `1` (`SUMMARY | 0/1 PASS | RC=1`)
- `--bogus`: exit `1` (`SUMMARY | 0/1 PASS | RC=1`)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25621288
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
