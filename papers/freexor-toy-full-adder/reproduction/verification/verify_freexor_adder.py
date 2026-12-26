import hashlib
import random
import sys
import time


MASK128 = (1 << 128) - 1


def sha256_128(data):
    return int.from_bytes(hashlib.sha256(data).digest()[:16], "big")


def enc_garble(wa, wb, gate_id, msg_int):
    """Dual-key H(wa || wb || gate_id) pad encryption of 128-bit wire label."""
    key = sha256_128(wa.to_bytes(16, "big") + wb.to_bytes(16, "big") + gate_id.to_bytes(4, "big"))
    return msg_int ^ key


def make_wire_pair(rng, delta):
    if not delta & 1:
        raise ValueError("Wire labels must have distinct selector bits")
    w0 = rng.getrandbits(128)
    w1 = w0 ^ delta
    return (w0, w1)


def garble_and_gate(in_a_pair, in_b_pair, out_pair, gate_id):
    """Point-and-Permute garbled AND gate: 4 entries indexed by (perm(wa), perm(wb))."""
    table = [0, 0, 0, 0]
    for va in (0, 1):
        wa = in_a_pair[va]
        pa = wa & 1
        for vb in (0, 1):
            wb = in_b_pair[vb]
            pb = wb & 1
            w_out = out_pair[va & vb]
            table[(pa << 1) | pb] = enc_garble(wa, wb, gate_id, w_out)
    return table


def eval_and_gate(wa, wb, table, gate_id):
    pa = wa & 1
    pb = wb & 1
    ct = table[(pa << 1) | pb]
    return enc_garble(wa, wb, gate_id, ct)




def main():
    t0 = time.time()
    all_ok = True
    rng = random.Random(20261206)

    # Global Free-XOR offset delta with LSB == 1 (ensuring Point-and-Permute W^0 and W^1 have opposite LSB!)
    delta = rng.getrandbits(128) | 1
    if not delta & 1:
        raise ValueError("The selector offset must be odd")

    # Build 1-bit Full Adder with Free-XOR:
    #   t1 = a ^ b            (Free-XOR: t1_pair = (a0^b0, a0^b0^delta))
    #   sum = t1 ^ cin        (Free-XOR: sum_pair = (t1_0^cin_0, t1_0^cin_0^delta))
    #   and1 = a & b          (Garbled AND, gate 0)
    #   and2 = cin & t1       (Garbled AND, gate 1)
    #   cout = and1 ^ and2    (Free-XOR: cout_pair = (and1_0^and2_0, and1_0^and2_0^delta))
    a_pair = make_wire_pair(rng, delta)
    b_pair = make_wire_pair(rng, delta)
    cin_pair = make_wire_pair(rng, delta)
    t1_pair = (a_pair[0] ^ b_pair[0], a_pair[0] ^ b_pair[0] ^ delta)
    sum_pair = (t1_pair[0] ^ cin_pair[0], t1_pair[0] ^ cin_pair[0] ^ delta)

    and1_pair = make_wire_pair(rng, delta)
    and2_pair = make_wire_pair(rng, delta)
    cout_pair = (and1_pair[0] ^ and2_pair[0], and1_pair[0] ^ and2_pair[0] ^ delta)

    tbl1 = garble_and_gate(a_pair, b_pair, and1_pair, gate_id=0)
    tbl2 = garble_and_gate(cin_pair, t1_pair, and2_pair, gate_id=1)

    print("=== PART 1: Theorem 1 — Yao Garbled Full Adder (Free-XOR + Point-and-Permute) ===")
    eval_ok = 0
    for a in (0, 1):
        for b in (0, 1):
            for cin in (0, 1):
                wa = a_pair[a]
                wb = b_pair[b]
                wcin = cin_pair[cin]
                wt1 = wa ^ wb
                wsum = wt1 ^ wcin
                wand1 = eval_and_gate(wa, wb, tbl1, gate_id=0)
                wand2 = eval_and_gate(wcin, wt1, tbl2, gate_id=1)
                wcout = wand1 ^ wand2
                got_sum = 0 if wsum == sum_pair[0] else (1 if wsum == sum_pair[1] else -1)
                got_cout = 0 if wcout == cout_pair[0] else (1 if wcout == cout_pair[1] else -1)
                exp_sum = a ^ b ^ cin
                exp_cout = (a & b) ^ (cin & (a ^ b))
                if got_sum == exp_sum and got_cout == exp_cout:
                    eval_ok += 1
    p1 = (eval_ok == 8 and len(tbl1) + len(tbl2) == 8)
    print(f"  Full Adder (3 XORs = 0 cts, 2 ANDs = 8 cts): truth-table={eval_ok}/8 -> PASS={p1}")
    if not p1:
        all_ok = False


    if not p1:
        raise SystemExit("full adder failed")
    try:
        make_wire_pair(rng, delta ^ 1)
    except ValueError:
        pass
    else:
        raise SystemExit("even selector offset was accepted")
    p, g = 167, 4
    for x in (3, 17, 32):
        for k in (1, 19, 37):
            if pow(pow(g,x,p),k,p) != pow(pow(g,k,p),x,p):
                raise SystemExit("honest-branch group identity failed")
    print("FREEXOR_ADDER_PASS rows=8 encrypted_rows=8")


if __name__ == "__main__":
    main()
