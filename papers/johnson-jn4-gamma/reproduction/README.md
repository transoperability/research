# Domination numbers of the Johnson graphs J(n,4) through nine points and bounds through twelve

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/p_j8_4_k5.drat`
- `inputs/t_j6_4_k2.cnf`
- `inputs/t_j6_4_k3.cnf`
- `inputs/t_j8_4_k5.cnf`
- `inputs/t_j8_4_k6.cnf`
- `inputs/t_j9_4_k6.cnf`
- `inputs/t_j9_4_k7.cnf`
- `inputs/t_j9_4_k8.cnf`
- `proof_files/C3/Proof.lean`
- `proof_files/C4/Proof.lean`
- `proof_files/C5/Proof.lean`
- `raw/K8_DRAT_BODY_MANIFEST.md`
- `raw/k10_ind_verdict.txt`
- `raw/k10_kissat.log`
- `raw/trim_j10_4_k10.log`
- `raw/trim_j10_4_k9.log`
- `raw/trim_j8_4_k5.log`
- `raw/trim_j9_4_k8.log`
- `raw/trim_j9_4_k8_replay_20261127_2321.log`
- `verification/jgamma_exh.py`
- `verification/jgamma_small.py`
- `verification/johnson_atmost2.py`
- `verification/totalizer_atmost.py`
- `verification/tri_cover.py`
- `verification/verify_gamma_witness.py`
- `witnesses/INDEX.json`
- `witnesses/gamma_jn4_n04.json`
- `witnesses/gamma_jn4_n05.json`
- `witnesses/gamma_jn4_n06.json`
- `witnesses/gamma_jn4_n07.json`
- `witnesses/gamma_jn4_n08.json`
- `witnesses/gamma_jn4_n09.json`
- `witnesses/gamma_jn4_n10.json`
- `witnesses/gamma_jn4_n11.json`
- `witnesses/gamma_jn4_n12.json`

## Replay

Run from this folder:

- `python3 verification/verify_gamma_witness.py witnesses`
- `drat-trim inputs/t_j8_4_k5.cnf certificates/p_j8_4_k5.drat`
- `grep -c 's VERIFIED' raw/trim_j9_4_k8_replay_20261127_2321.log`
- `grep -c 's VERIFIED' raw/trim_j9_4_k8.log`
- `python3 verification/verify_gamma_witness.py witnesses`
- `python3 verification/verify_gamma_witness.py witnesses`
- `python3 verification/verify_gamma_witness.py witnesses`
- `python3 verification/verify_gamma_witness.py witnesses`
- `grep -c '^s VERIFIED' raw/trim_j10_4_k10.log`
- `grep -c '^s VERIFIED' raw/trim_j10_4_k9.log`
- `python3 verification/johnson_atmost2.py 10 4 10 /tmp/chk_k10.cnf`
