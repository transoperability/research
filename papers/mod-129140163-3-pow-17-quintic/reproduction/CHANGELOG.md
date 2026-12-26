# Changelog

## 1.0.0 (2026-12-19)
- Lifted the odd-cycle perturbation law from precision 3^16 (43,046,721) to precision 3^17 (129,140,163).
- Proved the sextic threshold jump v_3(bin(1/2, 6) * 54^6) = 19, keeping the quintic truncation exact through 3^18.
- Introduced the O(log_3 n) Wolstenholme-block unit-factorial evaluator at block size B = 3^9 = 19,683.
- Resolved both t = 40 = (1111)_3 witnesses (k = 7,186,849 and k = 21,594,805) to y_k == 86,093,442 = 2 * 3^16 (mod 3^17), i.e. exact v_3 = 16.
- Established the mod-9 quintic cancellation law t_5(27r + 7) == 0 (mod 9).
- Standalone read-only verifier: 48/48 PASS, DIFF=0, 3/3 mutations rejected with rc=1.
