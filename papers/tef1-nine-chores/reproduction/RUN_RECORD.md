# Replay on 14 December 2026

Python 3.12.13 and Z3 5.3.3.0. Each command below gave identical output with -IB and -IBO. The SMT inputs are solver queries, without separate proof objects. The times in the paper are historical.

    python3 -IB verification/check_tef1_inputs.py
    Python 3.12.13; 5.3.3.0 430d19e697e2ec9bad79ff210d41b4a7a5fcfa3e 430d19e
    m=4: 50 exact assertions and 18 leaves
    m=4: Z3 QF_LRA unsat
    m=5: 143 exact assertions and 54 leaves
    m=5: Z3 QF_LRA unsat
    m=6: 416 exact assertions and 162 leaves
    m=6: Z3 QF_LRA unsat
    m=7: 1229 exact assertions and 486 leaves
    m=7: Z3 QF_LRA unsat
    m=8: 3662 exact assertions and 1458 leaves
    m=8: Z3 QF_LRA unsat

    python3 -IB verification/verify_tef1_threshold.py --witnesses
    TEF1_WITNESS_AND_M4_TO_M7_PASS

    python3 -IB verification/verify_tef1_threshold.py --cert certificates/tef1_n3_m8_qflra.smt2
    TEF1_CERT_PASS cert=certificates/tef1_n3_m8_qflra.smt2 unsat_verified=True

    python3 -IB verification/verify_table3_alpha.py
    TOTAL_ALLOCS=19683
    FINITE_ALLOCS=4374
    MIN_ALPHA=11/10
    MIN_ATTAINING_COUNT=3
    ATTAINING_SEQ=(2, 1, 3, 1, 3, 2, 1, 1, 3) BINDING=[(9, 3, 2, '11', '10', '11/10')]
    ATTAINING_SEQ=(2, 1, 3, 1, 3, 2, 1, 3, 1) BINDING=[(8, 3, 2, '11', '10', '11/10'), (9, 3, 2, '11', '10', '11/10')]
    ATTAINING_SEQ=(2, 1, 3, 1, 3, 2, 1, 3, 2) BINDING=[(8, 3, 2, '11', '10', '11/10')]
    SMALLEST_5_ALPHAS=11/10:3, 9/8:4, 7/6:5, 5/4:17, 9/7:3
    TEF1_TABLE3_ALPHA_PASS
