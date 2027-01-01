# Changelog

## 1.0.1 (2027-01-01)
- Shortened title to "Exact Thresholds and Capacity Bounds in Fixed-Tour Meal-Delivery Batching", formatted cover date as "January 1, 2027", and clarified Concept DOI 10.5281/zenodo.25421567 (all versions of this paper) vs. baseline study 10.5281/zenodo.25078528.
- Replaced "collapse" wording across title/theorem/abstract/table with the explicit non-positive net benefit statement for all delta > 0 when alpha * Delta_tour >= s.
- Separated the workload stability claim from the pooled single-server approximation in Theorem 3 and Section 4; identified the exact K-rider system as GI/D/K (Erlang-2 paired arrivals and K parallel deterministic servers) with mean in-tour completion (d_1 + tau_2)/2 per order, and added a workload proof.
- Stated section-by-section assumption scope explicitly across Abstract, Section 2, Section 3, and Table 1, derived W_batch(n) = (n-1)/(2*delta) directly in Section 3, and qualified the Abstract's optimizer uniqueness statement for threshold ties.
- Added closest prior-work citations (Ye et al. 2024, Stankevich-Tananko-Pagano 2022, Bhimaraju-Etesami-Varshney 2023) and removed the Acknowledgements section.
- Added a negative-delay remark after Theorem 1, the general-n capacity bound delta_max(n,K) = nK/(6+6n), and Section 5 (unified alpha-weighted cost under equally spaced drops with arrival-rate-independent ceiling n(n+1) >= 2/alpha).
- Updated Figure 1 bottom-bar label to reflect the true K=6 capacity curve and switched layout to A4 (5 pages).
- Upgraded verification/verify.py to read __file__ directly (removing inspect.getsource/sys.modules for Python 3.14 compatibility), fail closed on unknown arguments (exit code 2), support --negative tamper-rejection mode (4/4 rejected, exit code 1), and verify Section 5 and general-n capacity.
- Corrected the Section 5 remark after Proposition 1 following post-release review: in the unified model at delta=1, C_alpha(4,1) - C_alpha(3,1) = (7/2)*alpha - 1/2, so n=3 and n=4 tie only at alpha=1/7; at alpha=1/4 the optimum is uniquely n*=3, and for alpha in {1/3, 1/2, 2/3, 3/4} it is n*=2.
