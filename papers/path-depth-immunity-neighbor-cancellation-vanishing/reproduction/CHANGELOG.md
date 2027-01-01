# Changelog

## Version 1.0.1 (2027-01-01)

- Corrected the breadth-vs.-depth contrast under the stated valuation and local-star definition: on `P_3+C_4` (rim `v_0`), parallel `P_1` leaves at `p_{v_2} = 10` (`N = 23`) remain immune (`7 * (u_{v_0}(V) - u_{v_0}(H_{v_0})) = +128`, increasing to `+248` at `p_{v_2} = 50`); on `K_4` at `p = (1, 4, 1, 1)` (`N = 11`), `5 * (u_0(V) - u_0(H_0)) = +42` (not `+6`, which is the serial path-depth value). Added the exact general breadth identity `(d_C + 1 + p_w) * (u_w(V) - u_w(H_w)) = (N+1) * (Delta_D^(0)(w) + sum_{z in N_C(w)} (p_z - 1)) - (d_C + 1 + p_w) * (N - k_H)`.
- Added explicit literature attribution and bibliography for the average equal-treatment (EQ) altruistic hedonic game (Kerkmann and Rothe, COMSOC 2021), friend-oriented values (Dimitrov, Borm, Hendrickx, and Sung, 2006), strict-core blocking (Bogomolnaia and Jackson, 2002), and graph-restricted connected coalitions (Igarashi and Elkind, AAMAS 2016).
- Explicitly defined the vertices of `P_3+C_4` (`P_3`: `a_0a_1a_2`, `C_4`: `v_0v_1v_2v_3`), distinguished rim `v_0` (`Delta_D^(0) = 10 >= 7`) from `P_3` center `a_1` (`Delta_D^(0) = 6 < 8`, flips at `L = 22` with `8 * Delta u_{a_1} = -2`), and added the `a_1` row to Table 1.
- Strengthened Theorem 2(1) to an unconditional immunity bound `(d_C + 2) * (d_C + 3) > 0` for all `ell >= 1` and established the exact iff equivalence. Distinguished candidate blockers from strict blockers.
- Upgraded `verify_path_depth_avg_eq.py` from `83` to `104` exact rational checks (adding `19` breadth-comparison and breadth-identity checks, `2` `P_3+C_4` center checks, `--negative 1..2` exit `1`, and invalid CLI exit `2`).
- Added `README.md`, `CITATION.cff`, `CHANGELOG.md`, and `RUN_RECORD.md`.
