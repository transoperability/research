# One-node control of loopless XOR networks on multiples of four

Explicit loopless regular circulant binary networks controlled by one node below the complete-graph degree, with a dimension bound at the complete graph. Exact finite checks accompany the construction.

## Replay

From the extracted directory, check `shasum -a 256 -c SHA256SUMS` and run the following commands. Optional solver-dependent steps require the tools shown.

- `cd verification/circulants && python3 -I -B verify_v10_loopless_4t_all_k.py`
- `python3 -I -B verification/independent_checker_v10.py`
- `python3 -I -B verification/second_check/second_impl.py witnesses/v10_all_288_witnesses.txt`

## Reference

https://arxiv.org/abs/2611.08101v1
