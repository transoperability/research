# 1-to-1 Mapping: `TENSOR_RANK_233_GF4` ↔ Chengu Wang (`arXiv:2609.06725v2`) & Target Card
STATUS: COMPLETE

| Target / Paper Concept | Formal Bundle Artifact & Symbol | Exact Correspondence |
|---|---|---|
| Base field $\mathbb{F}_4 = \mathbb{F}_2[\omega]/(\omega^2+\omega+1)$ | `proof_files/TensorRank233GF4.lean` (`GF4`, `add4`, `mul4`, `inv4`) | Elements `0=0, 1=1, 2=w, 3=w+1`, XOR addition, $\omega^3 = 1$, $\omega^2 = \omega + 1$ |
| Hopcroft–Kerr $\langle 2,3,3\rangle$ upper bound $15$ | `witnesses/gf4_15term_witness.json` (`hk15_terms`), Lean `hk15_valid_233_gf4` | Explicit $15$-term bilinear algorithm over $\mathbb{F}_2 \subseteq \mathbb{F}_4$, verified on all $6\times 9\times 6 = 324$ entries |
| Wang §3.1–3.2 Subspace Lower-Bound Table $L(S)$ over $\mathbb{F}_4^{2\times 3}$ | `verify_tensor_rank_233_v1.py` (`build_orbits_and_L`), `gf4_15term_witness.json` | $565{,}722$ subspaces across $30$ total ($29$ nonempty) orbits: `1+2+7+11+7+2` |
| Wang §3.2 Prop. 3.1 Rank-1-Spanned Extension (`Mode-B`) | `verify_tensor_rank_233_v1.py` (`modeB_233`, `modeB_223`) | Exact quotient-bucket $\pi: K \to K/V$ test with pigeonhole pruning up to $e = 2$ |
| Wang §1.2 Conjecture ($\mathbf{R}_{\mathbb{F}}(\langle 2,3,3\rangle) = 15$) for $\mathbb{F}_4$ | `claim_ledger.json` (`C1`, `C2`), `certificates/tensor_rank_233_gf4_proof.md` | Settled: $\mathbf{R}_{\mathbb{F}_4}(\langle 2,3,3\rangle) = 15$ |
| Wang §4.2 Lemma 4.1 & Corollary 4.2 + new $a(z)=8$ contraction | `certificates/tensor_rank_233_gf4_proof.md` §4, `verify_tensor_rank_233_v1.py` (`modeB_223`) | Extends tight/one-excess column restrictions $S_z$ from $a(z)\ge 7$ to $a(z) \ge 9$ ($\#\{s:U_s z=0\}\le 5$) for arbitrary (rank-1 & rank-2) $U_s$ |
| Wang §5 Open Gap ("traces replayed by a separate small checker") | `certificates/gf4_trace_rk1.txt.gz` (`6,806` nodes), `gf4_trace_rk2.txt.gz` (`10,573` nodes), `verify_tensor_rank_233_v1.py` | Every `SYM`, `AZ9`, `CAP`, `DROP`, `SHORT`, `TAIL` node replayed independently without running search |
| Symmetry Group $G = \mathrm{PGL}_2(\mathbb{F}_4) \times \mathrm{PGL}_3(\mathbb{F}_4)$ | `certificates/gf4_pts_meta.txt`, `verify_tensor_rank_233_v1.py` (`verify_sym`) | Explicit invertible $(P, Q) \in \mathrm{GL}_2(\mathbb{F}_4)\times \mathrm{GL}_3(\mathbb{F}_4)$ certificates at all `SYM` nodes |
| Positive control (`r=15` admission) | `gf4_all1365_nosym.cpp` + `verify_tensor_rank_233_v1.py` | `hk15` passes `min_az=8 >= 8`, `620` distinct spans, `0` capacity failures |
