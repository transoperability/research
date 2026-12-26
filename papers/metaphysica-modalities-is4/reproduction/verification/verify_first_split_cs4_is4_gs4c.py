#!/usr/bin/env python3
"""Standalone pure-integer verifier for first word-pair separations across CS4, IS4, and crisp GS4.

Checks:
1. Exact modality counts for words of length <= 1, <= 2, <= 3 on all models (n <= 3):
   general (possibly fallible) CS4 (4, 11, 27) and infallible CS4, IS4, GS4c
   ((4, 4, 4), (11, 10, 10), (25, 20, 19)).
2. Minimal 2-world fallible CS4 witness separating DNB vs NB and BND vs BN (27 vs 25).
3. Unique length-2 split (BN vs ND) between CS4 and {IS4, GS4c} with minimal 3-world witness.
4. Unique length-3 split (DNN vs NND) between {CS4, IS4} and GS4c with minimal 3-world witnesses
   isolating downward confluence (DC) and local linearity (LL).
5. Two-operator {N, B} collapse from 31 (CS4) to 22 (IS4 and GS4c).
6. Positive and negative controls (fail-closed, pure integer bitmasks; --negative exits 2).
"""

import itertools
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def is_preorder(rel, n):
    for i in range(n):
        if not ((rel[i] >> i) & 1):
            return False
        for j in range(n):
            if ((rel[i] >> j) & 1) and (rel[j] & ~rel[i]):
                return False
    return True


def is_upset(mask, rel, n):
    for i in range(n):
        if ((mask >> i) & 1) and (rel[i] & ~mask):
            return False
    return True


def check_bc(pre, sq, n):
    for w in range(n):
        for v in range(n):
            if (sq[w] >> v) & 1:
                for vp in range(n):
                    if (pre[v] >> vp) & 1:
                        if not any(((pre[w] >> wp) & 1) and ((sq[wp] >> vp) & 1) for wp in range(n)):
                            return False
    return True


def check_fc(pre, sq, n):
    for w in range(n):
        for v in range(n):
            if (sq[w] >> v) & 1:
                for wp in range(n):
                    if (pre[w] >> wp) & 1:
                        if (sq[wp] & pre[v]) == 0:
                            return False
    return True


def check_ll(pre, n):
    for w in range(n):
        vs = [v for v in range(n) if (pre[w] >> v) & 1]
        for a in range(len(vs)):
            for b in range(a + 1, len(vs)):
                va, vb = vs[a], vs[b]
                if not (((pre[va] >> vb) & 1) or ((pre[vb] >> va) & 1)):
                    return False
    return True


def check_dc(pre, sq, n):
    for w in range(n):
        for v in range(n):
            if (pre[w] >> v) & 1:
                for vp in range(n):
                    if (sq[v] >> vp) & 1:
                        if not any(((sq[w] >> wp) & 1) and ((pre[wp] >> vp) & 1) for wp in range(n)):
                            return False
    return True


def apply_op(op, s_mask, pre, sq, bot, n):
    if op == "N":
        out = 0
        for w in range(n):
            ok = True
            for v in range(n):
                if ((pre[w] >> v) & 1) and ((s_mask >> v) & 1) and not ((bot >> v) & 1):
                    ok = False
                    break
            if ok:
                out |= 1 << w
        return out
    if op == "B":
        out = 0
        for w in range(n):
            ok = True
            for v in range(n):
                if ((pre[w] >> v) & 1) and (sq[v] & ~s_mask):
                    ok = False
                    break
            if ok:
                out |= 1 << w
        return out
    if op == "D":
        out = 0
        for w in range(n):
            ok = True
            for v in range(n):
                if ((pre[w] >> v) & 1) and (sq[v] & s_mask) == 0:
                    ok = False
                    break
            if ok:
                out |= 1 << w
        return out
    raise ValueError("Unsupported operator: " + str(op))


def eval_word(word, pre, sq, bot, val, n):
    cur = val
    for ch in reversed(word):
        cur = apply_op(ch, cur, pre, sq, bot, n)
    return cur


def all_preorders(n):
    rows_choices = [[m for m in range(1 << n) if (m >> i) & 1] for i in range(n)]
    out = []
    for rel in itertools.product(*rows_choices):
        if is_preorder(rel, n):
            out.append(rel)
    return out


def validate_model(pre, sq, bot, val, n, require_fc=False, require_gs4c=False):
    if not (is_preorder(pre, n) and is_preorder(sq, n)):
        return False
    if not (is_upset(bot, pre, n) and is_upset(bot, sq, n)):
        return False
    if not (is_upset(val, pre, n) and ((val & bot) == bot)):
        return False
    if not check_bc(pre, sq, n):
        return False
    if require_fc or require_gs4c:
        if not check_fc(pre, sq, n):
            return False
        all_w = (1 << n) - 1
        if apply_op("N", apply_op("D", bot, pre, sq, bot, n), pre, sq, bot, n) != all_w:
            return False
    if require_gs4c:
        if not (check_ll(pre, n) and check_dc(pre, sq, n)):
            return False
    return True


def run_negative_mode():
    # Fail-closed negative check: test that a corrupted claim (asserting DNB == NB
    # on the 2-world fallible CS4 witness) is rejected with exit code 2.
    pre, sq, bot, val_full = (1, 2), (3, 2), 2, 3
    if not validate_model(pre, sq, bot, val_full, 2, require_fc=False):
        print("NEGATIVE_CHECK_ERROR: fallible CS4 witness invalid")
        return 1
    dnb = eval_word("DNB", pre, sq, bot, val_full, 2)
    nb = eval_word("NB", pre, sq, bot, val_full, 2)
    if dnb != nb:
        print(f"NEGATIVE_REJECTED: falsified identity DNB=NB failed on 2-world fallible CS4 witness (DNB={dnb}, NB={nb})")
        return 2
    print("NEGATIVE_CHECK_ERROR: falsified identity was not rejected")
    return 1


def main():
    if "--negative" in sys.argv[1:]:
        sys.exit(run_negative_mode())
    if len(sys.argv) > 1:
        print("USAGE: verify_first_split_cs4_is4_gs4c.py [--negative]")
        sys.exit(2)

    fails = 0
    pos_ok = 0
    neg_ok = 0

    # 1. Enumerate all general (possibly fallible) CS4 models and all infallible models for n in {1, 2, 3}
    models_inf = {"CS4": [], "IS4": [], "GS4c": []}
    models_cs4_gen = []
    for n in (1, 2, 3):
        pres = all_preorders(n)
        for pre in pres:
            upsets = [v for v in range(1 << n) if is_upset(v, pre, n)]
            ll_ok = check_ll(pre, n)
            for sq in pres:
                if not check_bc(pre, sq, n):
                    continue
                fc_ok = check_fc(pre, sq, n)
                gs_ok = fc_ok and ll_ok and check_dc(pre, sq, n)
                bots = [b for b in upsets if is_upset(b, sq, n)]
                for bot in bots:
                    for val in upsets:
                        if (val & bot) != bot:
                            continue
                        models_cs4_gen.append((n, pre, sq, bot, val))
                        if bot == 0:
                            entry = (n, pre, sq, val)
                            models_inf["CS4"].append(entry)
                            if fc_ok:
                                models_inf["IS4"].append(entry)
                            if gs_ok:
                                models_inf["GS4c"].append(entry)

    words_le3 = [""]
    for length in (1, 2, 3):
        for tup in itertools.product("NBD", repeat=length):
            words_le3.append("".join(tup))

    sigs_inf = {}
    for logic in ("CS4", "IS4", "GS4c"):
        sigs_inf[logic] = {
            w: tuple(eval_word(w, pre, sq, 0, val, n) for (n, pre, sq, val) in models_inf[logic])
            for w in words_le3
        }
    sigs_cs4_gen = {
        w: tuple(eval_word(w, pre, sq, bot, val, n) for (n, pre, sq, bot, val) in models_cs4_gen)
        for w in words_le3
    }

    # Check exact class counts at lengths <= 1, <= 2, <= 3 on infallible models
    expected_inf = {
        1: {"CS4": 4, "IS4": 4, "GS4c": 4},
        2: {"CS4": 11, "IS4": 10, "GS4c": 10},
        3: {"CS4": 25, "IS4": 20, "GS4c": 19},
    }
    for lmax, exp in expected_inf.items():
        sub = [w for w in words_le3 if len(w) <= lmax]
        for logic in ("CS4", "IS4", "GS4c"):
            cnt = len({sigs_inf[logic][w] for w in sub})
            if cnt == exp[logic]:
                pos_ok += 1
            else:
                print(f"FAIL inf count lmax={lmax} logic={logic}: got {cnt}, expected {exp[logic]}")
                fails += 1

    # Check exact class counts at lengths <= 1, <= 2, <= 3 on general (possibly fallible) CS4 models
    expected_cs4_gen = {1: 4, 2: 11, 3: 27}
    for lmax, exp_cnt in expected_cs4_gen.items():
        sub = [w for w in words_le3 if len(w) <= lmax]
        cnt = len({sigs_cs4_gen[w] for w in sub})
        if cnt == exp_cnt:
            pos_ok += 1
        else:
            print(f"FAIL cs4_gen count lmax={lmax}: got {cnt}, expected {exp_cnt}")
            fails += 1

    # Check minimal 2-world fallible CS4 witness separating DNB vs NB and BND vs BN
    # W={0,1}, pre=equality (1,2), sq: 0 sq 1 (3,2), bot={1} (2)
    f_pre, f_sq, f_bot = (1, 2), (3, 2), 2
    if (
        validate_model(f_pre, f_sq, f_bot, 3, 2, require_fc=False)
        and validate_model(f_pre, f_sq, f_bot, 2, 2, require_fc=False)
        and eval_word("DNB", f_pre, f_sq, f_bot, 3, 2) == 3
        and eval_word("NB", f_pre, f_sq, f_bot, 3, 2) == 2
        and eval_word("BND", f_pre, f_sq, f_bot, 2, 2) == 2
        and eval_word("BN", f_pre, f_sq, f_bot, 2, 2) == 3
    ):
        pos_ok += 1
    else:
        print("FAIL 2-world fallible CS4 witness for DNB!=NB and BND!=BN")
        fails += 1

    # Check unique length-2 split: BN vs ND
    words_le2 = [w for w in words_le3 if len(w) <= 2]
    le2_splits = []
    for i in range(len(words_le2)):
        for j in range(i + 1, len(words_le2)):
            w1, w2 = words_le2[i], words_le2[j]
            eq_c = sigs_inf["CS4"][w1] == sigs_inf["CS4"][w2]
            eq_cg = sigs_cs4_gen[w1] == sigs_cs4_gen[w2]
            eq_i = sigs_inf["IS4"][w1] == sigs_inf["IS4"][w2]
            eq_g = sigs_inf["GS4c"][w1] == sigs_inf["GS4c"][w2]
            if len({eq_c, eq_cg, eq_i, eq_g}) > 1:
                le2_splits.append((tuple(sorted((w1, w2))), eq_c, eq_cg, eq_i, eq_g))
    if le2_splits == [(("BN", "ND"), False, False, True, True)]:
        pos_ok += 1
    else:
        print("FAIL le2_splits:", le2_splits)
        fails += 1

    # Check unique length-3 split between IS4 and GS4c: DNN vs {NBN, NND}
    is4_vs_gs4c = []
    for i in range(len(words_le3)):
        for j in range(i + 1, len(words_le3)):
            w1, w2 = words_le3[i], words_le3[j]
            eq_i = sigs_inf["IS4"][w1] == sigs_inf["IS4"][w2]
            eq_g = sigs_inf["GS4c"][w1] == sigs_inf["GS4c"][w2]
            if (not eq_i) and eq_g:
                is4_vs_gs4c.append(tuple(sorted((w1, w2))))
    if sorted(is4_vs_gs4c) == [("DNN", "NBN"), ("DNN", "NND")]:
        pos_ok += 1
    else:
        print("FAIL is4_vs_gs4c:", is4_vs_gs4c)
        fails += 1

    # 2. Minimal 3-world CS4 witness separating BN and ND
    # W={0,1,2}, 0 <= 1, 0 sq 2, bot=0, V={2}
    m_cs4_pre, m_cs4_sq, m_cs4_bot, m_cs4_v = (3, 2, 4), (5, 2, 4), 0, 4
    if (
        validate_model(m_cs4_pre, m_cs4_sq, m_cs4_bot, m_cs4_v, 3, require_fc=False)
        and not check_fc(m_cs4_pre, m_cs4_sq, 3)
        and eval_word("BN", m_cs4_pre, m_cs4_sq, m_cs4_bot, m_cs4_v, 3) == 2
        and eval_word("ND", m_cs4_pre, m_cs4_sq, m_cs4_bot, m_cs4_v, 3) == 3
    ):
        pos_ok += 1
    else:
        print("FAIL minimal CS4 BN vs ND witness")
        fails += 1

    # 3. Minimal 3-world IS4 witness (LL=True, DC=False) separating DNN and NND
    # W={0,1,2}, 0 <= 1, 1 sq 2, bot=0, V={2}
    m_is4_dc_pre, m_is4_dc_sq, m_is4_dc_bot, m_is4_dc_v = (3, 2, 4), (1, 6, 4), 0, 4
    if (
        validate_model(m_is4_dc_pre, m_is4_dc_sq, m_is4_dc_bot, m_is4_dc_v, 3, require_fc=True)
        and check_ll(m_is4_dc_pre, 3)
        and not check_dc(m_is4_dc_pre, m_is4_dc_sq, 3)
        and eval_word("DNN", m_is4_dc_pre, m_is4_dc_sq, m_is4_dc_bot, m_is4_dc_v, 3) == 6
        and eval_word("NND", m_is4_dc_pre, m_is4_dc_sq, m_is4_dc_bot, m_is4_dc_v, 3) == 7
        and eval_word("NBN", m_is4_dc_pre, m_is4_dc_sq, m_is4_dc_bot, m_is4_dc_v, 3) == 7
    ):
        pos_ok += 1
    else:
        print("FAIL minimal IS4 (LL=True, DC=False) DNN vs NND witness")
        fails += 1

    # 4. Companion 3-world IS4 witness (DC=True, LL=False) separating DNN and NND
    # W={0,1,2}, 2 <= 0, 2 <= 1, 1 sq 0, bot=0, V={0}
    m_is4_ll_pre, m_is4_ll_sq, m_is4_ll_bot, m_is4_ll_v = (1, 2, 7), (1, 3, 4), 0, 1
    if (
        validate_model(m_is4_ll_pre, m_is4_ll_sq, m_is4_ll_bot, m_is4_ll_v, 3, require_fc=True)
        and check_dc(m_is4_ll_pre, m_is4_ll_sq, 3)
        and not check_ll(m_is4_ll_pre, 3)
        and eval_word("DNN", m_is4_ll_pre, m_is4_ll_sq, m_is4_ll_bot, m_is4_ll_v, 3)
        != eval_word("NND", m_is4_ll_pre, m_is4_ll_sq, m_is4_ll_bot, m_is4_ll_v, 3)
    ):
        pos_ok += 1
    else:
        print("FAIL companion IS4 (DC=True, LL=False) DNN vs NND witness")
        fails += 1

    # 5. Check {N, B} 31 -> 22 collapse on IS4 and GS4c
    w_data = json.loads(ROOT.joinpath("witnesses", "meta_witnesses.json").read_text())
    nb_words = w_data["cs4_nb"]["words"]
    nb_is4_cnt = len({
        tuple(eval_word(w, pre, sq, 0, val, n) for (n, pre, sq, val) in models_inf["IS4"])
        for w in nb_words
    })
    nb_gs4c_cnt = len({
        tuple(eval_word(w, pre, sq, 0, val, n) for (n, pre, sq, val) in models_inf["GS4c"])
        for w in nb_words
    })
    if len(nb_words) == 31 and nb_is4_cnt == 22 and nb_gs4c_cnt == 22:
        pos_ok += 1
    else:
        print(f"FAIL nb collapse: cs4={len(nb_words)}, is4={nb_is4_cnt}, gs4c={nb_gs4c_cnt}")
        fails += 1

    # 6. Negative controls
    # NC1: Reject CS4 witness as an IS4 model
    if not validate_model(m_cs4_pre, m_cs4_sq, m_cs4_bot, m_cs4_v, 3, require_fc=True):
        neg_ok += 1
    else:
        print("FAIL negative control 1")
        fails += 1

    # NC2: Reject IS4 witnesses as GS4c models
    if (
        not validate_model(m_is4_dc_pre, m_is4_dc_sq, m_is4_dc_bot, m_is4_dc_v, 3, require_gs4c=True)
        and not validate_model(m_is4_ll_pre, m_is4_ll_sq, m_is4_ll_bot, m_is4_ll_v, 3, require_gs4c=True)
    ):
        neg_ok += 1
    else:
        print("FAIL negative control 2")
        fails += 1

    # NC3: Reject non-upset valuation V={0} on 0 <= 1
    if not validate_model((3, 2, 4), (1, 2, 4), 0, 1, 3, require_fc=False):
        neg_ok += 1
    else:
        print("FAIL negative control 3")
        fails += 1

    # NC4: Reject 2-world fallible CS4 witness as an IS4 model (fails N_Diamond)
    if not validate_model(f_pre, f_sq, f_bot, 2, 2, require_fc=True):
        neg_ok += 1
    else:
        print("FAIL negative control 4")
        fails += 1

    if fails > 0:
        sys.exit(1)

    print(
        f"FIRST_SPLIT_PASS le1=(4,4,4,4) le2=(11,11,10,10) le3=(27,25,20,19) "
        f"nb_collapse=(31,22,22) positive_controls={pos_ok}/19 negative_controls={neg_ok}/4"
    )


if __name__ == "__main__":
    main()
