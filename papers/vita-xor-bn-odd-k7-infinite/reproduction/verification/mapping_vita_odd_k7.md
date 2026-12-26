# Verification Mapping (`XOR_BN_ODD_K7_INFINITE`)

STATUS: COMPLETE

| Claim | Mathematical / Formal Component | Verified Artifact |
|---|---|---|
| `m0_sq_eq_p2_universal` | Arbitrary odd-$k$ nilpotent squaring $M_0^2 = P^2$ on $\mathbb{F}_2[Z_{2R}]$ | `proof_files/VitaXorBnOddK7.lean` (`0 sorryAx`) |
| $M_0^2 = P^2$ finite check | Explicit verification for odd $k \in \{5, 7, \dots, 17\}$ | `verification/verify_vita_odd_k7.py` |
| `4t+1 >= 17` infinite proof | $8 \times 8 / 9 \times 9$ $\mathbb{F}_2[x,T]$ resultants (`gcd=433`, deg 8 irred, `ord=51`, `hit_bad=None`) + `n=17,21,25` | `VitaXorBnOddK7.lean` + `verify_vita_odd_k7.py` |
| `4t+3 >= 19` infinite proof | $8 \times 8 / 9 \times 9$ $\mathbb{F}_2[x,T]$ resultants (`gcd=6039`, deg 12 irred, `ord=35`, `hit_bad=None`, `cof_{(0,3)}(0)=1`) + `n=19,23,27` | `VitaXorBnOddK7.lean` + `verify_vita_odd_k7.py` |
| `n = 15` boundary & `15..203` Krylov | `C=[0,7,8,4,9,6,10]` on $Z_{14}$ + `95` consecutive odd $n \in [15..203]$ | `witnesses/k7_witnesses.json` + `verify_vita_odd_k7.py` |
| Exact `F_2[x]` alignment & negctrl | `det29 == eval_biv(cp)` exact + `4/4` adversarial negative controls | `verify_vita_odd_k7.py` |
