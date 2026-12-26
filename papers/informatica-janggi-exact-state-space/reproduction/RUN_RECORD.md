# Run record — version 1.0.0, 10 December 2026

Fresh unpack of `informatica-janggi-exact-state-space-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 9/9 OK; the file set equals the list |
| C1 verification/verify_janggi_exact_complexity.py | PASS | 0.9 s | THM1_DP_5REGION: matches=324/324, P(2,5,2,5)=1457601002568716544 |
| C2 verification/verify_janggi_exact_complexity.py | PASS | 0.9 s | N_full=2870116040986980773201799732849914138750908392 (2.8701e45), ratio N_full/N_32=3.581970 |
| C3 verification/verify_janggi_exact_complexity.py | PASS | 0.9 s | THM3_BIKJANG:     N_face=70714231586104403743658604908785479393211131 (7.0714e43), frac=2.4638% |
| C4 verification/verify_janggi_exact_complexity.py | PASS | 0.9 s | THM4B_KKR_BFS:    static=7128 (2x=14256), nonface=4914, legal_directed=8676 = 4257 (L) + 4257 (R) + 162 (GoE screened-ch |
| C5 verification/verify_janggi_exact_complexity.py | PASS | 0.9 s | THM4A_PARK_AUDIT: M_Park mod P=1439861521686080868, gcd(M_Park,P)=108, N_full/M_Park=12.2079 |
| tectonic main.tex | PASS |  | 0 warnings, 14 pages |
