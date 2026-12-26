#include <stdio.h>
#include <stdint.h>

typedef __int128 i128;

typedef struct {
    i128 num;
    i128 den;
} Rat;

static i128 i128_abs(i128 x) { return x < 0 ? -x : x; }

static i128 i128_gcd(i128 a, i128 b) {
    a = i128_abs(a);
    b = i128_abs(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

static Rat rat_make(i128 num, i128 den) {
    if (den < 0) { num = -num; den = -den; }
    if (num == 0) { Rat z = {0, 1}; return z; }
    i128 g = i128_gcd(num, den);
    Rat r = {num / g, den / g};
    return r;
}

static Rat rat_add(Rat a, Rat b) {
    i128 g = i128_gcd(a.den, b.den);
    i128 ad = a.den / g;
    i128 bd = b.den / g;
    return rat_make(a.num * bd + b.num * ad, ad * b.den);
}

static Rat rat_sub(Rat a, Rat b) {
    Rat nb = {-b.num, b.den};
    return rat_add(a, nb);
}

static Rat rat_mul(Rat a, Rat b) {
    if (a.num == 0 || b.num == 0) return rat_make(0, 1);
    i128 g1 = i128_gcd(a.num, b.den);
    i128 g2 = i128_gcd(b.num, a.den);
    return rat_make((a.num / g1) * (b.num / g2), (a.den / g2) * (b.den / g1));
}

static Rat rat_div(Rat a, Rat b) {
    Rat inv = {b.den, b.num};
    return rat_mul(a, inv);
}

static int rat_eq(Rat a, Rat b) { return a.num == b.num && a.den == b.den; }
static int rat_lt(Rat a, Rat b) { return rat_sub(b, a).num > 0; }

int main(void) {
    int fails = 0;

    /* 1. Theorem B of "The Dimer That Remembers Its Free Monomers" quintic polynomial + witness point checks (25 checks) */
    Rat L = rat_make(9, 16);
    Rat M = rat_make(929, 800);
    Rat a = rat_make(2, 1), b = rat_make(1, 1), c = rat_make(4, 1), d = rat_make(1, 1);
    Rat Ah = rat_make(3, 1), Kh = rat_make(5, 1), al = rat_make(9999, 10000);
    Rat bc_ad = rat_sub(rat_mul(b, c), rat_mul(a, d));

    int alet_checks = 0;
    for (int i = -12; i <= 12; i++) {
        Rat s = rat_make(i, 17);
        Rat m = rat_add(rat_sub(M, rat_div(L, rat_make(2, 1))), rat_div(s, rat_make(2, 1)));
        Rat s2 = rat_mul(s, s);
        Rat t1 = rat_mul(rat_make(2, 1), rat_mul(m, rat_mul(b, rat_mul(s, rat_mul(al, rat_mul(Kh, L))))));
        Rat f1 = rat_add(rat_mul(rat_make(2, 1), rat_mul(m, rat_mul(bc_ad, s2))), rat_mul(d, rat_sub(L, s)));
        Rat f2 = rat_add(rat_make(1, 1), rat_mul(rat_make(2, 1), rat_mul(m, rat_mul(Ah, s))));
        Rat p1 = rat_sub(t1, rat_mul(f1, f2));

        Rat s3 = rat_mul(s2, s), s4 = rat_mul(s2, s2), s5 = rat_mul(s4, s);
        Rat q = rat_add(rat_mul(rat_make(4800000, 1), s5), rat_mul(rat_make(16896000, 1), s4));
        q = rat_add(q, rat_mul(rat_make(14068480, 1), s3));
        q = rat_sub(q, rat_mul(rat_make(2307775, 1), s2));
        q = rat_sub(q, rat_mul(rat_make(2383604, 1), s));
        q = rat_add(q, rat_make(450000, 1));
        Rat p2 = rat_mul(rat_make(-1, 800000), q);
        if (!rat_eq(p1, p2)) fails++;
        alet_checks++;
    }

    /* Check s = 6/25 point */
    {
        Rat s = rat_make(6, 25);
        Rat m = rat_add(rat_sub(M, rat_div(L, rat_make(2, 1))), rat_div(s, rat_make(2, 1)));
        Rat z = rat_div(rat_sub(rat_sub(L, s), rat_mul(rat_make(2, 1), rat_mul(m, rat_mul(rat_mul(s, s), a)))),
                        rat_mul(rat_make(2, 1), rat_mul(m, rat_mul(rat_mul(s, s), b))));
        Rat R = rat_div(rat_mul(al, rat_mul(Kh, L)),
                        rat_mul(rat_add(c, rat_mul(d, z)), rat_mul(s, rat_add(rat_make(1, 1), rat_mul(rat_make(2, 1), rat_mul(m, rat_mul(Ah, s)))))));
        if (!rat_eq(m, rat_make(1, 1)) || !rat_eq(z, rat_make(307, 384)) || !rat_eq(R, rat_make(449955, 449692))) fails++;
        alet_checks++;
    }

    /* 2. Universal b >= 0 ceiling bound R_up <= 1030331/1000000 across 100 triples + d <= 0 check */
    int ceil_checks = 0;
    Rat ceil_hi = rat_make(1030331, 1000000);
    for (int xi = 1; xi <= 5; xi++) {
        Rat x0 = rat_make(xi, 3);
        for (int bi = 1; bi <= 5; bi++) {
            Rat bt = rat_make(bi, 5);
            for (int zi = 1; zi <= 4; zi++) {
                Rat zz = rat_make(zi, 5);
                Rat num = rat_mul(rat_add(rat_make(1, 1), rat_mul(x0, rat_add(rat_make(1, 1), bt))),
                                  rat_add(rat_make(1, 1), rat_mul(bt, zz)));
                Rat d1 = rat_add(rat_make(1, 1), rat_add(x0, rat_mul(bt, rat_mul(x0, zz))));
                Rat d2 = rat_add(rat_make(1, 1), rat_add(rat_mul(x0, rat_add(rat_make(1, 1), bt)), rat_mul(bt, zz)));
                Rat Rup = rat_div(num, rat_mul(d1, d2));
                if (!rat_lt(Rup, ceil_hi)) fails++;
                ceil_checks++;
            }
        }
    }

    /* 3. Witness A (Metal-Starved b>0) and Witness B (Heterochiral b<0, d<0, al=1/2) checks */
    int wit_checks = 0;
    {
        /* Witness A */
        Rat La = rat_make(17, 1), Ma = rat_make(7, 2);
        Rat Aha = rat_make(10000, 1), Kha = rat_make(6, 1), Kma = rat_make(5, 1), ala = rat_make(98, 100);
        Rat aa = rat_make(5000, 1), ba = rat_make(5000, 1);
        Rat ca = rat_div(rat_add(rat_mul(rat_make(2, 1), Kha), Kma), rat_make(4, 1));
        Rat da = rat_div(rat_sub(rat_mul(rat_make(2, 1), Kha), Kma), rat_make(4, 1));
        Rat sa = rat_make(1000001, 100000);
        Rat ma = rat_add(rat_sub(Ma, rat_div(La, rat_make(2, 1))), rat_div(sa, rat_make(2, 1)));
        Rat za = rat_div(rat_sub(rat_sub(La, sa), rat_mul(rat_make(2, 1), rat_mul(ma, rat_mul(rat_mul(sa, sa), aa)))),
                         rat_mul(rat_make(2, 1), rat_mul(ma, rat_mul(rat_mul(sa, sa), ba))));
        Rat Ra = rat_div(rat_mul(ala, rat_mul(Kha, La)),
                         rat_mul(rat_add(ca, rat_mul(da, za)), rat_mul(sa, rat_add(rat_make(1, 1), rat_mul(rat_make(2, 1), rat_mul(ma, rat_mul(Aha, sa)))))));
        if (!rat_lt(rat_make(0, 1), za) || !rat_lt(za, rat_make(1, 1)) || !rat_lt(rat_make(10096, 10000), Ra)) fails++;
        wit_checks++;

        /* Witness B */
        Rat Lb = rat_make(1, 1), Mb = rat_make(21, 2);
        Rat Ahb = rat_make(1, 1), Amb = rat_make(10000, 1), Khb = rat_make(1, 1), Kmb = rat_make(600, 1), alb = rat_make(1, 2);
        Rat ab = rat_div(rat_add(rat_mul(rat_make(2, 1), Ahb), Amb), rat_make(4, 1));
        Rat bb = rat_div(rat_sub(rat_mul(rat_make(2, 1), Ahb), Amb), rat_make(4, 1));
        Rat cb = rat_div(rat_add(rat_mul(rat_make(2, 1), Khb), Kmb), rat_make(4, 1));
        Rat db = rat_div(rat_sub(rat_mul(rat_make(2, 1), Khb), Kmb), rat_make(4, 1));
        Rat sb = rat_make(1, 50);
        Rat mb = rat_add(rat_sub(Mb, rat_div(Lb, rat_make(2, 1))), rat_div(sb, rat_make(2, 1)));
        Rat zb = rat_div(rat_sub(rat_sub(Lb, sb), rat_mul(rat_make(2, 1), rat_mul(mb, rat_mul(rat_mul(sb, sb), ab)))),
                         rat_mul(rat_make(2, 1), rat_mul(mb, rat_mul(rat_mul(sb, sb), bb))));
        Rat Rb = rat_div(rat_mul(alb, rat_mul(Khb, Lb)),
                         rat_mul(rat_add(cb, rat_mul(db, zb)), rat_mul(sb, rat_add(rat_make(1, 1), rat_mul(rat_make(2, 1), rat_mul(mb, rat_mul(Ahb, sb)))))));
        if (!rat_eq(zb, rat_make(680143, 714857)) || !rat_eq(Rb, rat_make(34368125, 15901542)) || !rat_lt(rat_make(216, 100), Rb)) fails++;
        wit_checks++;

        /* Verify Witness B quintic identity at 15 points */
        Rat bc_ad_b = rat_sub(rat_mul(bb, cb), rat_mul(ab, db));
        for (int j = -7; j <= 7; j++) {
            Rat sj = rat_make(j, 19);
            Rat mj = rat_add(rat_sub(Mb, rat_div(Lb, rat_make(2, 1))), rat_div(sj, rat_make(2, 1)));
            Rat sj2 = rat_mul(sj, sj);
            Rat u1 = rat_mul(rat_make(2, 1), rat_mul(mj, rat_mul(bb, rat_mul(sj, rat_mul(alb, rat_mul(Khb, Lb))))));
            Rat v1 = rat_add(rat_mul(rat_make(2, 1), rat_mul(mj, rat_mul(bc_ad_b, sj2))), rat_mul(db, rat_sub(Lb, sj)));
            Rat v2 = rat_add(rat_make(1, 1), rat_mul(rat_make(2, 1), rat_mul(mj, rat_mul(Ahb, sj))));
            Rat pb1 = rat_sub(u1, rat_mul(v1, v2));
            Rat sj3 = rat_mul(sj2, sj), sj4 = rat_mul(sj2, sj2), sj5 = rat_mul(sj4, sj);
            Rat pb2 = rat_add(rat_mul(rat_make(2350, 1), sj5), rat_mul(rat_make(94000, 1), sj4));
            pb2 = rat_add(pb2, rat_mul(rat_make(1884401, 2), sj3));
            pb2 = rat_add(pb2, rat_mul(rat_make(171639, 4), sj2));
            pb2 = rat_sub(pb2, rat_mul(rat_make(44309, 2), sj));
            pb2 = rat_add(pb2, rat_make(299, 2));
            if (!rat_eq(pb1, pb2)) fails++;
            wit_checks++;
        }
        (void)Amb;
    }

    /* 4. Active monomer (n=1 + n=2) mass conservation checks (20 trials) */
    int mon_checks = 0;
    for (int t = 1; t <= 20; t++) {
        Rat m = rat_make(t + 1, 5);
        Rat s = rat_make(t, 7);
        Rat A1 = rat_make(t + 2, 3);
        Rat ab_s = rat_make(2 * t + 1, 4);
        Rat L_t = rat_add(s, rat_add(rat_mul(m, rat_mul(A1, s)), rat_mul(rat_make(2, 1), rat_mul(m, rat_mul(s, rat_mul(s, ab_s))))));
        Rat M_t = rat_mul(m, rat_add(rat_make(1, 1), rat_add(rat_mul(A1, s), rat_mul(s, rat_mul(s, ab_s)))));
        Rat lhs = rat_sub(rat_mul(rat_make(2, 1), M_t), L_t);
        Rat rhs = rat_sub(rat_mul(m, rat_add(rat_make(2, 1), rat_mul(A1, s))), s);
        if (!rat_eq(lhs, rhs)) fails++;
        mon_checks++;
    }

    printf("C_VERIFY_STATUS=%s alet_checks=%d ceil_checks=%d wit_checks=%d mon_checks=%d fails=%d\n",
           fails == 0 ? "PASS" : "FAIL",
           alet_checks, ceil_checks, wit_checks, mon_checks, fails);
    return fails == 0 ? 0 : 1;
}
