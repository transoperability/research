# Proof notes

The proofs are in `paper/main.tex`. This note lists the ingredients.

1. Appending a shared symbol `a` to both words replaces the generating polynomial `E_a` of the common subsequences ending in `a` by `z(1 + sum_i E_i)` and leaves the other `E_i` unchanged (Lemma 1).
2. For `(01201, 10210)` the 18 common subsequences give `0 = E_{q-1} = ... = E_3 <= E_2 <= E_1 = E_0` coefficientwise (Lemma 2).
3. Replacing a smallest entry at each step dominates every other choice in every degree (Theorem 1). The descending suffix does this.
4. The ascending suffix starts with `2` and replaces `E_2 = z + 2z^2` instead of a zero polynomial. At `n = 6`, `t = 4` this costs exactly 2 outputs.
5. The inequality `4(n-4) > 6(n-t-2)` iff `n + 2 < 3t` compares two binomial expressions only (`SeqReconRefutation.lean`). It is not a derived formula for either intersection.
