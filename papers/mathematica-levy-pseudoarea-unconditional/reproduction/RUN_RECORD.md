# Replay results for version 1.0.3

Both scripts use the standard library. The table lists the expected outputs in normal and optimized mode. Verify all files except the manifest itself with the command below.

| Step | Result | Last line |
| --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | 11/11 OK |
| python3 -I -B verification/verify_levy_pseudoarea_20261202.py | PASS | LEVY_PASS checks=30 fails=0 superadd_witnesses=7 ce_phi_sq=1344/1369 thm22_bug_n=3..50 positive_controls=3 negative_controls=4 |
| python3 -I -B verification/verify_perturbation_and_family_v1.py | PASS | PERTURB_FAMILY_PASS checks=21 fails=0 eps=1/1000 det_err_ceil=398 phi_sq_lb_num=74526738088189052798000 family_samples=10 positive_controls=2 negative_controls=3 |
