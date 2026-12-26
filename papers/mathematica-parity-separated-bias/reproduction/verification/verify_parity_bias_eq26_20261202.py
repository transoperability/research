#!/usr/bin/env python3
"""
Exact equality cases for the parity-separated partition comparison.
Verifies exact Remark 10.2 equality set {2, 6} for q_ed^{ou,(BW)}(n) == p(n/2)
across all even n in [2, 4000]. Zero assert statements, zero floating-point gates.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verify_parity_bias_20261202 import compute_dp_tables  # noqa: E402


def main():
    p, _po, _qed_a, _qod_a, qed_bw, _qod_bw = compute_dp_tables(4000)
    eq_set = [n for n in range(2, 4001, 2) if qed_bw[n] == p[n // 2]]
    strict_rest = all(qed_bw[n] < p[n // 2] for n in range(2, 4001, 2) if n not in (2, 6))
    # Adversarial negative control: n=4 must be strictly less (qed_bw[4]=1 < p(2)=2)
    negctrl_n4_strict = (qed_bw[4] < p[2]) and (qed_bw[4] != p[2])
    if eq_set != [2, 6] or not strict_rest or not negctrl_n4_strict:
        print(f"PARITY_EQ26_FAIL eq_set={eq_set} strict_rest={strict_rest} neg_n4={negctrl_n4_strict}")
        return 1
    print("PARITY_EQ26_PASS eq_set=[2,6] strict_other_even_le_4000=True negctrl=1/1")
    return 0


if __name__ == "__main__":
    sys.exit(main())
