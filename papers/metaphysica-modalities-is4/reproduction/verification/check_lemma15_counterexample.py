import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json, pathlib
from check_meta_witnesses_v3 import is_preorder, is_upset, check_bc, check_fc, check_ll, check_dc, apply_op

ROOT = pathlib.Path(__file__).resolve().parent.parent
W = json.loads((ROOT / "witnesses" / "lemma15_counterexample.json").read_text())
n, pre, sq, bot, V = W["n"], W["pre"], W["sq"], W["bot"], W["V"]
if not (is_preorder(pre, n) and is_preorder(sq, n)): raise SystemExit("Check failed")
if not (is_upset(bot, pre, n) and is_upset(bot, sq, n)): raise SystemExit("Check failed")
if not (is_upset(V, pre, n) and (V & bot) == bot): raise SystemExit("Check failed")
if not (check_bc(pre, sq, n) and check_fc(pre, sq, n) and check_ll(pre, n) and check_dc(pre, sq, n)): raise SystemExit("Check failed")
all_w = (1 << n) - 1
if not (apply_op("N", apply_op("D", bot, pre, sq, bot, n), pre, sq, bot, n) == all_w): raise SystemExit("Check failed")

neg_V = apply_op("N", V, pre, sq, bot, n)
# Check that 1 in neg_V and 0 <= 1 yet 0 not in neg_V (fails pre-downset)
if not (((neg_V >> 1) & 1) == 1 and ((pre[0] >> 1) & 1) == 1 and ((neg_V >> 0) & 1) == 0): raise SystemExit("Check failed")
print(f"LEMMA15_COUNTEREXAMPLE_OK W=2 bot=0b{bot:b} V=0b{V:b} neg_V=0b{neg_V:b} downset=False")
