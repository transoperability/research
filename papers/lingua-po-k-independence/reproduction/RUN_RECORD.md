# Run record — version 1.0.3, 15 December 2026

Fresh unpack verification of `long-singleton-intersections-reproduction-1.0.3.zip` into an empty directory.

| Step | Result | Last line / summary |
| --- | --- | --- |
| `shasum -a 256 -c SHA256SUMS` | PASS | 11/11 OK; file set matches `SHA256SUMS` |
| `python3 -I -B verification/verify_po_k_indep_20261202.py` | PASS | `PO_INTERSECTION_PASS checks=16 fails=0 s2_monos=51_max=4 s3_monos=285_univ=19 s4_k6_len=9_dfa=17_len10surv=0 sep_s5_12=14..42 benchmarks=2 omission_checks=3` |
| `python3 -I -B -O verification/verify_po_k_indep_20261202.py` | PASS | `PO_INTERSECTION_PASS checks=16 fails=0 s2_monos=51_max=4 s3_monos=285_univ=19 s4_k6_len=9_dfa=17_len10surv=0 sep_s5_12=14..42 benchmarks=2 omission_checks=3` |
| `python3 -I -B verification/verify_s4_forced_transitions.py` | PASS | `S4_FORCED_TRANSITIONS_PASS checks=7 fails=0 k2_max_len=6_cnt=69 k6_word=bbaababaa_len=9_advances=18 baa_occs=2_l2_acc_runs=1 scanned_le10=2047_acc=1 omit_inf=5_l5_states=17_edges6=20_edges5=21 pert_inf=1_ext_no_l6=1` |
| `python3 -I -B -O verification/verify_s4_forced_transitions.py` | PASS | `S4_FORCED_TRANSITIONS_PASS checks=7 fails=0 k2_max_len=6_cnt=69 k6_word=bbaababaa_len=9_advances=18 baa_occs=2_l2_acc_runs=1 scanned_le10=2047_acc=1 omit_inf=5_l5_states=17_edges6=20_edges5=21 pert_inf=1_ext_no_l6=1` |

Release PDF built from paper/main.tex with Tectonic.
