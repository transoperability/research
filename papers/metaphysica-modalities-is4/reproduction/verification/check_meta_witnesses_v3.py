import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
W = json.loads((ROOT / "witnesses" / "meta_witnesses.json").read_text())

def is_preorder(R, n):
    for i in range(n):
        if not ((R[i] >> i) & 1): return False
        for j in range(n):
            if (R[i] >> j) & 1 and (R[j] & ~R[i]): return False
    return True

def is_upset(S, R, n):
    for i in range(n):
        if (S >> i) & 1 and (R[i] & ~S): return False
    return True

def check_bc(pre, sq, n): # w sq v & v pre vp => exists wp: w pre wp & wp sq vp
    for w in range(n):
        for v in range(n):
            if (sq[w] >> v) & 1:
                for vp in range(n):
                    if (pre[v] >> vp) & 1:
                        if not any(((pre[w] >> wp) & 1) and ((sq[wp] >> vp) & 1) for wp in range(n)):
                            return False
    return True

def check_fc(pre, sq, n): # w sq v & w pre wp => exists vp: wp sq vp & v pre vp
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
            for b in range(a+1, len(vs)):
                va, vb = vs[a], vs[b]
                if not (((pre[va] >> vb) & 1) or ((pre[vb] >> va) & 1)):
                    return False
    return True

def check_dc(pre, sq, n): # w pre v & v sq vp => exists wp: w sq wp & wp pre vp
    for w in range(n):
        for v in range(n):
            if (pre[w] >> v) & 1:
                for vp in range(n):
                    if (sq[v] >> vp) & 1:
                        if not any(((sq[w] >> wp) & 1) and ((pre[wp] >> vp) & 1) for wp in range(n)):
                            return False
    return True

def apply_op(op, S, pre, sq, bot, n):
    # Exact Pacheco arXiv:2609.00736v1 Def 3 semantics (bot worlds may serve as witnesses):
    if op == "N":
        # w |= ~phi iff forall v >= w: if v |= phi then v in W^bot
        out = 0
        for w in range(n):
            ok = True
            for v in range(n):
                if (pre[w] >> v) & 1 and ((S >> v) & 1) and not ((bot >> v) & 1):
                    ok = False; break
            if ok: out |= (1 << w)
        return out
    if op == "B":
        # w |= []phi iff forall v >= w, forall u (v sq u): u |= phi
        out = 0
        for w in range(n):
            ok = True
            for v in range(n):
                if (pre[w] >> v) & 1 and (sq[v] & ~S):
                    ok = False; break
            if ok: out |= (1 << w)
        return out
    if op == "D":
        # w |= <>phi iff forall v >= w, exists u (v sq u and u |= phi) -- Def 3 literally!
        out = 0
        for w in range(n):
            ok = True
            for v in range(n):
                if (pre[w] >> v) & 1 and (sq[v] & S) == 0:
                    ok = False; break
            if ok: out |= (1 << w)
        return out
    raise ValueError(op)

def eval_word(word, m, n):
    pre, sq, bot, V = m
    cur = V
    for ch in reversed(word):
        cur = apply_op(ch, cur, pre, sq, bot, n)
    return cur

def verify_case(key, logic):
    d = W[key]
    words, n, models = d["words"], d["n"], d["models"]
    all_w = (1 << n) - 1
    for idx, m in enumerate(models):
        pre, sq, bot, V = m
        if not (is_preorder(pre, n) and is_preorder(sq, n)): raise SystemExit(f"{key} m{idx} not preorder")
        if not (is_upset(bot, pre, n) and is_upset(bot, sq, n)): raise SystemExit(f"{key} m{idx} bot not upset")
        if not (is_upset(V, pre, n) and ((V & bot) == bot)): raise SystemExit(f"{key} m{idx} bad V")
        if not (check_bc(pre, sq, n)): raise SystemExit(f"{key} m{idx} not BC")
        if logic in ("IS4", "GS4c"):
            if not (check_fc(pre, sq, n)): raise SystemExit(f"{key} m{idx} not FC")
            # Axiom N_D: |- ~<>bot holds globally across all worlds under exact Def 3
            if not (apply_op("N", apply_op("D", bot, pre, sq, bot, n), pre, sq, bot, n) == all_w): raise SystemExit(f"{key} m{idx} fails N_D")
        if logic == "GS4c":
            if not (check_ll(pre, n) and check_dc(pre, sq, n)): raise SystemExit(f"{key} m{idx} not LL/DC")
    sigs = {w: tuple(eval_word(w, m, n) for m in models) for w in words}
    if not (len(set(sigs.values())) == len(words)): raise SystemExit(f"{key} separation failed")
    print(f"META_WITNESS_V3_OK {key} words={len(words)} models={len(models)} n={n}")

if __name__ == "__main__":
    verify_case("cs4_bd", "CS4")
    verify_case("cs4_nb", "CS4")
    verify_case("is4_nd", "IS4")
    verify_case("gs4c", "GS4c")
    print("ALL_META_WITNESSES_V3_VERIFIED")
