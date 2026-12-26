# Verification for 1.0.2 · 15 December 2026

Lean 4.35.0 ran with warnings treated as errors. The six axiom reports are for the finite statements in the Lean file. The Python checks gave identical output with and without optimization. SHA256SUMS lists every file except itself.

The compressed certificate is included. The checker uses drat-trim for the folded formulas and the three aperiodicity exclusions.

### verify_boundary_cyclotomic_vs_aperiodic.py

    BOUNDARY_CYCLOTOMIC_VS_APERIODIC_PASS n6_t1_t2=True n6_per_only=1 n6_aper=0 n180_arith_excl=2/2 table1_t1t2=(1050:TT,2310:TT,6300:TF) positive_controls=2/2 negative_controls=3/3

### verify_musica_vuza.py

    MUSICA VUZA T2 FUGLEDE VERIFIED: z120_z180_drat=54/54 lean_obstructions=2/2 table1_drat=3/3 vuza_spectral=6/6 positive_controls=1/1 negative_controls=3/3 folded=56/56 three_prime=21/21 table1_cnf=3/3 laba=6/6

### verify_musica_vuza_v2.py

    MUSICA VUZA T2 FUGLEDE VERIFIED: z120_z180_drat=54/54 lean_obstructions=2/2 table1_drat=3/3 vuza_spectral=6/6 positive_controls=1/1 negative_controls=3/3 folded=56/56 three_prime=21/21 table1_cnf=3/3 laba=6/6

