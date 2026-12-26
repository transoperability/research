/*
 * Addendum-A (base results / base study Addendum) - Integer-Only ISO C99 Verifier
 * Target: Bishal Deb & Alan D. Sokal, arXiv:2507.18959v1 (and Chen-Wang arXiv:2610.09362v1)
 * Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326) | Author: Henry Chan Jung
 * Exact arbitrary-precision base-10^9 integer arithmetic. Zero banned primitives.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BASE 1000000000LL
#define MAX_LIMBS 160

typedef struct {
    int sign; /* -1, 0, +1 */
    int len;
    uint32_t d[MAX_LIMBS];
} BigInt;

static void bi_zero(BigInt *a) {
    a->sign = 0;
    a->len = 0;
}

static void bi_norm(BigInt *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) {
        a->len--;
    }
    if (a->len == 0) {
        a->sign = 0;
    }
}

static void bi_from_i64(BigInt *a, int64_t v) {
    bi_zero(a);
    if (v == 0) return;
    uint64_t uv;
    if (v < 0) {
        a->sign = -1;
        uv = (uint64_t)(-(v + 1)) + 1ULL;
    } else {
        a->sign = 1;
        uv = (uint64_t)v;
    }
    while (uv > 0) {
        a->d[a->len++] = (uint32_t)(uv % (uint64_t)BASE);
        uv /= (uint64_t)BASE;
    }
}

static void bi_copy(BigInt *dst, const BigInt *src) {
    dst->sign = src->sign;
    dst->len = src->len;
    if (src->len > 0) {
        memcpy(dst->d, src->d, (size_t)src->len * sizeof(uint32_t));
    }
}

static void bi_neg(BigInt *a) {
    a->sign = -a->sign;
}

static int bi_cmp_abs(const BigInt *a, const BigInt *b) {
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (int i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static int bi_cmp(const BigInt *a, const BigInt *b) {
    if (a->sign != b->sign) return (a->sign < b->sign) ? -1 : 1;
    if (a->sign == 0) return 0;
    return a->sign * bi_cmp_abs(a, b);
}

static void bi_add_abs(BigInt *out, const BigInt *a, const BigInt *b) {
    int n = (a->len > b->len) ? a->len : b->len;
    uint64_t carry = 0;
    for (int i = 0; i < n; i++) {
        uint64_t av = (i < a->len) ? a->d[i] : 0;
        uint64_t bv = (i < b->len) ? b->d[i] : 0;
        uint64_t s = av + bv + carry;
        if (s >= (uint64_t)BASE) {
            out->d[i] = (uint32_t)(s - (uint64_t)BASE);
            carry = 1;
        } else {
            out->d[i] = (uint32_t)s;
            carry = 0;
        }
    }
    if (carry) {
        if (n >= MAX_LIMBS) { fprintf(stderr, "OVERFLOW\n"); exit(2); }
        out->d[n++] = (uint32_t)carry;
    }
    out->len = n;
    out->sign = (n > 0) ? 1 : 0;
}

static void bi_sub_abs(BigInt *out, const BigInt *a, const BigInt *b) {
    /* Assumes |a| >= |b| */
    int64_t borrow = 0;
    for (int i = 0; i < a->len; i++) {
        int64_t av = (int64_t)a->d[i];
        int64_t bv = (i < b->len) ? (int64_t)b->d[i] : 0;
        int64_t diff = av - bv - borrow;
        if (diff < 0) {
            diff += BASE;
            borrow = 1;
        } else {
            borrow = 0;
        }
        out->d[i] = (uint32_t)diff;
    }
    out->len = a->len;
    out->sign = 1;
    bi_norm(out);
}

static void bi_add(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt ta, tb;
    bi_copy(&ta, a);
    bi_copy(&tb, b);
    if (ta.sign == 0) { bi_copy(out, &tb); return; }
    if (tb.sign == 0) { bi_copy(out, &ta); return; }
    if (ta.sign == tb.sign) {
        bi_add_abs(out, &ta, &tb);
        out->sign = ta.sign;
    } else {
        int c = bi_cmp_abs(&ta, &tb);
        if (c == 0) {
            bi_zero(out);
        } else if (c > 0) {
            bi_sub_abs(out, &ta, &tb);
            out->sign = ta.sign;
        } else {
            bi_sub_abs(out, &tb, &ta);
            out->sign = tb.sign;
        }
    }
}

static void bi_sub(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt nb;
    bi_copy(&nb, b);
    bi_neg(&nb);
    bi_add(out, a, &nb);
}

static void bi_mul(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt res;
    bi_zero(&res);
    if (a->sign == 0 || b->sign == 0) {
        bi_zero(out);
        return;
    }
    if (a->len + b->len > MAX_LIMBS) {
        fprintf(stderr, "MUL OVERFLOW (%d + %d)\n", a->len, b->len);
        exit(2);
    }
    for (int i = 0; i < a->len + b->len; i++) res.d[i] = 0;
    for (int i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        for (int j = 0; j < b->len; j++) {
            uint64_t cur = (uint64_t)res.d[i + j] + (uint64_t)a->d[i] * (uint64_t)b->d[j] + carry;
            res.d[i + j] = (uint32_t)(cur % (uint64_t)BASE);
            carry = cur / (uint64_t)BASE;
        }
        if (carry) {
            res.d[i + b->len] += (uint32_t)carry;
        }
    }
    res.len = a->len + b->len;
    res.sign = a->sign * b->sign;
    bi_norm(&res);
    bi_copy(out, &res);
}

static void bi_mul_i64(BigInt *out, const BigInt *a, int64_t k) {
    BigInt bk;
    bi_from_i64(&bk, k);
    bi_mul(out, a, &bk);
}

static void bi_divmod_u32(BigInt *q, uint32_t *rem, const BigInt *a, uint32_t b) {
    BigInt res;
    bi_zero(&res);
    uint64_t r = 0;
    for (int i = a->len - 1; i >= 0; i--) {
        uint64_t cur = r * (uint64_t)BASE + a->d[i];
        res.d[i] = (uint32_t)(cur / b);
        r = cur % b;
    }
    res.len = a->len;
    res.sign = a->sign;
    bi_norm(&res);
    bi_copy(q, &res);
    if (rem) *rem = (uint32_t)r;
}

/* Exact BigInt division using Knuth/binary search per base-10^9 digit */
static void bi_divmod_abs(BigInt *q, BigInt *r, const BigInt *a, const BigInt *b) {
    if (b->sign == 0) { fprintf(stderr, "DIV0\n"); exit(2); }
    if (bi_cmp_abs(a, b) < 0) {
        bi_zero(q);
        bi_copy(r, a);
        r->sign = (r->len > 0) ? 1 : 0;
        return;
    }
    if (b->len == 1) {
        uint32_t rem32 = 0;
        bi_divmod_u32(q, &rem32, a, b->d[0]);
        q->sign = (q->len > 0) ? 1 : 0;
        bi_from_i64(r, (int64_t)rem32);
        return;
    }
    BigInt cur, prod, tmp;
    bi_zero(&cur);
    bi_zero(q);
    q->len = a->len;
    for (int i = a->len - 1; i >= 0; i--) {
        /* cur = cur * BASE + a->d[i] */
        if (cur.len > 0) {
            if (cur.len + 1 >= MAX_LIMBS) { fprintf(stderr, "DIV OVF\n"); exit(2); }
            for (int j = cur.len; j > 0; j--) cur.d[j] = cur.d[j - 1];
            cur.d[0] = a->d[i];
            cur.len++;
        } else if (a->d[i] != 0) {
            cur.d[0] = a->d[i];
            cur.len = 1;
            cur.sign = 1;
        }
        uint32_t lo = 0, hi = (uint32_t)(BASE - 1), best = 0;
        if (bi_cmp_abs(&cur, b) >= 0) {
            while (lo <= hi) {
                uint32_t mid = lo + (hi - lo) / 2;
                bi_mul_i64(&prod, b, (int64_t)mid);
                prod.sign = (prod.len > 0) ? 1 : 0;
                int c = bi_cmp_abs(&prod, &cur);
                if (c <= 0) {
                    best = mid;
                    lo = mid + 1;
                } else {
                    if (mid == 0) break;
                    hi = mid - 1;
                }
            }
        }
        q->d[i] = best;
        if (best > 0) {
            bi_mul_i64(&prod, b, (int64_t)best);
            bi_sub_abs(&tmp, &cur, &prod);
            bi_copy(&cur, &tmp);
        }
    }
    q->sign = 1;
    bi_norm(q);
    bi_copy(r, &cur);
}

static void bi_div_exact(BigInt *q, const BigInt *a, const BigInt *b) {
    if (a->sign == 0) { bi_zero(q); return; }
    BigInt aa, bb, rem;
    bi_copy(&aa, a); aa.sign = 1;
    bi_copy(&bb, b); bb.sign = 1;
    bi_divmod_abs(q, &rem, &aa, &bb);
    if (rem.sign != 0) {
        fprintf(stderr, "NON-EXACT DIVISION\n");
        exit(2);
    }
    q->sign = a->sign * b->sign;
    bi_norm(q);
}

static void bi_from_str(BigInt *a, const char *s) {
    bi_zero(a);
    int neg = 0;
    if (*s == '-') { neg = 1; s++; }
    else if (*s == '+') { s++; }
    while (*s) {
        bi_mul_i64(a, a, 10);
        BigInt dig;
        bi_from_i64(&dig, (int64_t)(*s - '0'));
        bi_add(a, a, &dig);
        s++;
    }
    if (neg && a->sign != 0) a->sign = -1;
}

static void bi_binom(BigInt *out, int n, int k) {
    if (k < 0 || k > n) { bi_zero(out); return; }
    if (k > n - k) k = n - k;
    bi_from_i64(out, 1);
    for (int i = 1; i <= k; i++) {
        bi_mul_i64(out, out, (int64_t)(n - k + i));
        uint32_t rem = 0;
        bi_divmod_u32(out, &rem, out, (uint32_t)i);
        if (rem != 0) { fprintf(stderr, "BINOM ERR\n"); exit(2); }
    }
}

static void bi_fact(BigInt *out, int n) {
    bi_from_i64(out, 1);
    for (int i = 2; i <= n; i++) {
        bi_mul_i64(out, out, (int64_t)i);
    }
}

static void poly_eval_bi(BigInt *out, const BigInt *coeffs_asc, int len, int64_t x) {
    bi_zero(out);
    for (int i = len - 1; i >= 0; i--) {
        bi_mul_i64(out, out, x);
        bi_add(out, out, &coeffs_asc[i]);
    }
}

static void poly_shift_bi(BigInt *out, const BigInt *coeffs_asc, int len, int64_t shift) {
    for (int i = 0; i < len; i++) bi_zero(&out[i]);
    for (int k = 0; k < len; k++) {
        BigInt pow_s, term, bc;
        bi_from_i64(&pow_s, 1);
        for (int j = 0; j <= k; j++) {
            bi_binom(&bc, k, j);
            bi_mul(&term, &coeffs_asc[k], &bc);
            bi_mul(&term, &term, &pow_s);
            bi_add(&out[k - j], &out[k - j], &term);
            bi_mul_i64(&pow_s, &pow_s, shift);
        }
    }
}

static const char *PH4_STR[18] = {
    "7182310845000",
    "-91353562156250",
    "497784847802175",
    "-1570369689676465",
    "3223112311325359",
    "-4555601942594270",
    "4550375065647133",
    "-3211207570785605",
    "1535369832813081",
    "-414374897864450",
    "-15139856822316",
    "71089693897560",
    "-35296214827864",
    "10086265677840",
    "-1866928047192",
    "221813253360",
    "-15457075776",
    "481713480"
};
static const char *PH4_SH5_STR[18] = {
    "2568195212800000",
    "24110472063132000",
    "109248573716540300",
    "286457802322661340",
    "485076729741602859",
    "570560866051656595",
    "488918132332982658",
    "314828764123592635",
    "155345775996182331",
    "59386904231204750",
    "17658739003102884",
    "4073000354127720",
    "721389256019936",
    "96214589624400",
    "9343484426808",
    "623073023280",
    "25488570024",
    "481713480"
};
static const char *PH5_STR[31] = {
    "129743121799804296322000000",
    "-2456487034572219466977300000",
    "21519626509755761306056735000",
    "-117018697510061988936452716000",
    "445691984804682545644154539950",
    "-1270087844950866061946595737620",
    "2822607258477359991115687092806",
    "-5032508683275415269044979247270",
    "7347387866459457905779561229340",
    "-8920574603618505246575337732890",
    "9114738160003185790850762786054",
    "-7911482746675442094166007681740",
    "5876851023451274093862121306270",
    "-3757565471820601656238473944590",
    "2076938455137653189337150124160",
    "-995399056302942195907948035490",
    "414345131848099773279107309220",
    "-149857168883115682050587566840",
    "47043474153511397809209126600",
    "-12786132610288877865917980640",
    "2996407484012469601304539320",
    "-601848460766208019091563240",
    "102767211717021953767923360",
    "-14756456400705241288255440",
    "1756275208547061165804720",
    "-169907621305247104410720",
    "13002728710703338545984",
    "-756341441342381545920",
    "31376151241865383680",
    "-825803962422681600",
    "10350213374353536"
};
static const char *PH5_SH8_STR[31] = {
    "2012248325178517035692108454582000000",
    "19317948100834094378338548179156700000",
    "77843690905940017035327409210375455000",
    "186819100496127530003781244870636396000",
    "308278157486198005753298469143233031950",
    "377918670088244629764568366012463187340",
    "361026410026517443069518103856252514806",
    "277505745916695700423366076692551767130",
    "175560783021748079987123714829275265100",
    "92939636963072674965449415328335139270",
    "41684434601263694325057899774865651174",
    "15988635341872249649861509827398563700",
    "5281739237821390799527887469482297070",
    "1510558529133000210003541379263217010",
    "375403162834934447139981650159912080",
    "81261815911243383383355402710393950",
    "15339309220604122440834592687189220",
    "2524954430275924149963110240929160",
    "362007739971775583732174751090120",
    "45096725310065202849424824090400",
    "4862677827220434689159910604920",
    "451376309439508263787007035160",
    "35800498664102516897432482080",
    "2401881057488986883287268400",
    "134468479314969361011929520",
    "6165944119985429384687520",
    "225551696192361107728704",
    "6329421822780688057920",
    "127939572301805694720",
    "1658247247422167040",
    "10350213374353536"
};
static const char *Q4_STR[13] = {
    "2130653820000",
    "-1374429603000",
    "-26316342159300",
    "86613310314270",
    "-131785182930573",
    "118779684188016",
    "-68160217656496",
    "25232779767764",
    "-5848451958466",
    "772714018728",
    "-44128237860",
    "-89739090",
    "27783"
};
static const char *Q4_SH3662_STR[13] = {
    "15004402711997082858178384708614148132640000",
    "49346002516222179404958617113658951098357600",
    "146746072514396409761995820886631491167600",
    "198407103146918758265343578307819130502",
    "160949650099385051099349780132447283",
    "87036230101894056637029650967488",
    "32943407289223340779113795992",
    "8905642207663152922106932",
    "1719442685442056705918",
    "232359306960151008",
    "20931071136192",
    "1131157062",
    "27783"
};
static const char *DQ_STR[7] = {
    "23470",
    "36723",
    "-237911",
    "297370",
    "-138036",
    "19539",
    "189"
};
static const char *DQ_SH5_STR[7] = {
    "9170560",
    "15545488",
    "9712864",
    "2893900",
    "421314",
    "25209",
    "189"
};

/* Exact integer-cleared Routh-Hurwitz check (Bareiss-scaled Routh table).
 * For a0 x^d + a1 x^{d-1} + ... + ad (all a_i > 0):
 * R_0 = [a0, a2, a4, ...], R_1 = [a1, a3, a5, ...], prev_piv = 1.
 * R_k[j] = (R_{k-1}[0] * R_{k-2}[j+1] - R_{k-2}[0] * R_{k-1}[j+1]) / prev_piv
 * (when k >= 2, dividing by prev_piv = R_{k-2}[0] keeps exact integers & preserves signs
 *  as long as all prior leading entries are > 0!).
 * Wait: standard Bareiss Routh uses prev_piv = R_{k-3}[0] (with R_{-1}[0]=1, R_0[0] not divided on step 2).
 * Specifically:
 *   step 2: num = R1[0]*R0[j+1] - R0[0]*R1[j+1], div by 1
 *   step 3: num = R2[0]*R1[j+1] - R1[0]*R2[j+1], div by R1[0]? No! Wait: let's check!
 *   Actually without dividing by R_{k-3}, just divide by 1 for small d, or use gcd!
 *   Let's check exact Bareiss identity: R_k[j] is divisible by R_{k-2}[0]? No, R_2 = R1*R0 - R0*R1.
 *   R_3 = R2*R1 - R1*R2 = R1 * (R2*... - R2*...) -> divisible by R1[0]!!
 *   In general for Routh array: R_k = (R_{k-1}[0]*R_{k-2}[j+1] - R_{k-2}[0]*R_{k-1}[j+1]) / R_{k-3}[0]
 *   with R_{-1}[0] = 1, R_0[0] = 1 (Wait: at k=2, R_{-1} = 1; at k=3, R_0 = a0? Let's test or just scale by exact positive factor!).
 *   Even simpler & 100% overflow-safe: multiply row by R_{k-1}[0] > 0 without dividing (or divide by 10^9/gcd if needed),
 *   no, wait: for d <= 20, dividing by R_{k-3}[0]? Let's verify in C: if we check exactness via bi_div_exact,
 *   wait: at k=3, R_3[j] = R_2[0]*R_1[j+1] - R_1[0]*R_2[j+1]. Since R_2[0] = R_1[0]*R_0[1] - R_0[0]*R_1[1],
 *   mod R_1[0]: R_2[0] === -R_0[0]*R_1[1], so R_3[j] === -R_0[0]*R_1[1]*R_1[j+1] (NOT 0 mod R_1[0], divisible by R_0[0]!).
 *   YES!! R_3[j] = (R_1[0]*R_0[1] - R_0[0]*R_1[1])*R_1[j+1] - R_1[0]*(R_1[0]*R_0[j+2] - R_0[0]*R_1[j+2]) -> NOT divisible by R_0[0] either!
 *   Wait: R_3[j] mod R_1[0] = -R_0[0]*R_1[1]*R_1[j+1] (not 0). So the exact Bareiss divisor for Routh is:
 *   Wait: in standard Routh-Hurwitz, R_k[j] = H_{k-1} * ... is the Sylvester/Hurwitz determinant, where the Bareiss
 *   divisor is R_{k-2}[0] ONLY starting at k=4? No! Let's just use exact Hurwitz matrix Bareiss OR unreduced positive-scaled Routh!
 *   Wait: in Routh, we only need exact signs of the leading entries! If we compute the exact leading principal minors
 *   of the Hurwitz matrix H(p) via Bareiss (which IS 100% exact integer division at every step!),
 *   p is strictly Hurwitz iff ALL d leading principal minors of the Hurwitz matrix are > 0!
 */
static int bareiss_det_sign(BigInt *mat, int sz) {
    /* mat is sz x sz row-major, modified in place. Returns -1, 0, +1. */
    int sign = 1;
    BigInt prev_piv, piv, t1, t2, num;
    bi_from_i64(&prev_piv, 1);
    for (int k = 0; k < sz; k++) {
        if (mat[k * sz + k].sign == 0) {
            int sw = -1;
            for (int r = k + 1; r < sz; r++) {
                if (mat[r * sz + k].sign != 0) { sw = r; break; }
            }
            if (sw == -1) return 0;
            for (int c = 0; c < sz; c++) {
                BigInt tmp;
                bi_copy(&tmp, &mat[k * sz + c]);
                bi_copy(&mat[k * sz + c], &mat[sw * sz + c]);
                bi_copy(&mat[sw * sz + c], &tmp);
            }
            sign = -sign;
        }
        bi_copy(&piv, &mat[k * sz + k]);
        for (int i = k + 1; i < sz; i++) {
            for (int j = k + 1; j < sz; j++) {
                bi_mul(&t1, &mat[i * sz + j], &piv);
                bi_mul(&t2, &mat[i * sz + k], &mat[k * sz + j]);
                bi_sub(&num, &t1, &t2);
                bi_div_exact(&mat[i * sz + j], &num, &prev_piv);
            }
            bi_zero(&mat[i * sz + k]);
        }
        bi_copy(&prev_piv, &piv);
    }
    return sign * mat[(sz - 1) * sz + (sz - 1)].sign;
}

/* Exact Hurwitz stability check via Hurwitz matrix leading principal minors (Bareiss).
 * For p(x) = a0 x^d + a1 x^{d-1} + ... + ad (all a_i > 0):
 * Hurwitz matrix H has H[i][j] = a_{2*i + 1 - j} (0 if out of 0..d).
 * Returns 1 if strictly Hurwitz, 0 otherwise, setting fail_k to first non-positive minor order (1..d).
 */
static int hurwitz_check_exact(const BigInt *a, int d, int *fail_k) {
    if (d <= 0) return 1;
    if (a[0].sign <= 0) { if (fail_k) *fail_k = 0; return 0; }
    for (int sz = 1; sz <= d; sz++) {
        BigInt *M = (BigInt *)malloc((size_t)(sz * sz) * sizeof(BigInt));
        if (!M) { fprintf(stderr, "OOM\n"); exit(2); }
        for (int i = 0; i < sz; i++) {
            for (int j = 0; j < sz; j++) {
                int idx = 2 * i + 1 - j;
                if (idx >= 0 && idx <= d) bi_copy(&M[i * sz + j], &a[idx]);
                else bi_zero(&M[i * sz + j]);
            }
        }
        int sgn = bareiss_det_sign(M, sz);
        free(M);
        if (sgn <= 0) {
            if (fail_k) *fail_k = sz;
            return 0;
        }
    }
    return 1;
}

/* Compute S^{(r)}(n, k) for 0 <= n <= max_n */
static void build_S(int r, int max_n, BigInt S[26][26]) {
    for (int n = 0; n <= max_n; n++)
        for (int k = 0; k <= max_n; k++)
            bi_zero(&S[n][k]);
    bi_from_i64(&S[0][0], 1);
    for (int n = 1; n <= max_n; n++) {
        for (int k = 1; k <= n; k++) {
            BigInt b, t1, t2;
            bi_binom(&b, n + (r - 1) * k - 1, r - 1);
            bi_mul(&t1, &b, &S[n - 1][k - 1]);
            if (k <= n - 1) bi_mul_i64(&t2, &S[n - 1][k], (int64_t)k);
            else bi_zero(&t2);
            bi_add(&S[n][k], &t1, &t2);
        }
    }
}

/* Compute C^{(r)}(n, k) for 0 <= n <= max_n */
static void build_C(int r, int max_n, BigInt C[26][26]) {
    for (int n = 0; n <= max_n; n++)
        for (int k = 0; k <= max_n; k++)
            bi_zero(&C[n][k]);
    bi_from_i64(&C[0][0], 1);
    BigInt rf;
    bi_fact(&rf, r - 1);
    for (int n = 1; n <= max_n; n++) {
        for (int k = 1; k <= n; k++) {
            BigInt b, t1, t2;
            bi_binom(&b, n + (r - 1) * k - 1, r - 1);
            bi_mul(&t1, &rf, &b);
            bi_mul(&t1, &t1, &C[n - 1][k - 1]);
            if (k <= n - 1) bi_mul_i64(&t2, &C[n - 1][k], (int64_t)(n + (r - 1) * k - 1));
            else bi_zero(&t2);
            bi_add(&C[n][k], &t1, &t2);
        }
    }
}

/* Exact integer-scaled Hermite-Sylvester signature for degree d polynomial c0 x^d + ... + cd.
 * Let P_m = c0^m * p_m (pure integer! satisfies P_0 = d,
 *   P_m = sum_{j=1}^{min(m,d)} (-1)^{j-1} c_j * c0^{j-1} * ... wait:
 *   e_j = c_j / c_0, so c_0^m p_m = sum_{j=1}^{m-1} (-1)^{j-1} c_j c_0^{j-1} (c_0^{m-j} p_{m-j}) + (-1)^{m-1} m c_m c_0^{m-1}
 *   Wait: e_j * p_{m-j} * c_0^m = (c_j/c_0) * (c_0^{m-j} p_{m-j}) * c_0^j = c_j * c_0^{j-1} * P_{m-j}!
 *   And multiplying row i by c_0^i and col j by c_0^j gives det((P_{i+j})) = c_0^{sz*(sz-1)} * det((p_{i+j})),
 *   which has the EXACT SAME SIGN as det((p_{i+j})) since c_0 > 0 and sz*(sz-1) is even!!).
 */
static int full_hermite_neg_inertia(const BigInt *c, int d) {
    BigInt P[20], c0pow[20];
    bi_from_i64(&c0pow[0], 1);
    for (int i = 1; i <= 2 * d; i++) bi_mul(&c0pow[i], &c0pow[i - 1], &c[0]);
    bi_from_i64(&P[0], (int64_t)d);
    for (int m = 1; m <= 2 * d - 2; m++) {
        BigInt s, term;
        bi_zero(&s);
        int lim = (m <= d) ? m : d;
        for (int j = 1; j <= lim; j++) {
            if (j == m) {
                bi_mul_i64(&term, &c[j], (int64_t)m);
                bi_mul(&term, &term, &c0pow[m - 1]);
            } else {
                bi_mul(&term, &c[j], &c0pow[j - 1]);
                bi_mul(&term, &term, &P[m - j]);
            }
            if ((j - 1) % 2 == 1) bi_neg(&term);
            bi_add(&s, &s, &term);
        }
        bi_copy(&P[m], &s);
    }
    int prev_sgn = 1;
    int sc = 0;
    for (int sz = 1; sz <= d; sz++) {
        BigInt M[100];
        for (int i = 0; i < sz; i++)
            for (int j = 0; j < sz; j++)
                bi_copy(&M[i * sz + j], &P[i + j]);
        int sgn = bareiss_det_sign(M, sz);
        if (sgn == 0) return -1;
        if (prev_sgn * sgn < 0) sc++;
        prev_sgn = sgn;
    }
    return sc;
}

static int run_verification(int corrupt_case) {
    int fails = 0;

    /* Load polynomials */
    BigInt PH4[18], PH4_sh5[18], PH4_chk[18];
    for (int i = 0; i < 18; i++) { bi_from_str(&PH4[i], PH4_STR[i]); bi_from_str(&PH4_sh5[i], PH4_SH5_STR[i]); }
    BigInt PH5[31], PH5_sh8[31], PH5_chk[31];
    for (int i = 0; i < 31; i++) { bi_from_str(&PH5[i], PH5_STR[i]); bi_from_str(&PH5_sh8[i], PH5_SH8_STR[i]); }
    BigInt Q4[13], Q4_sh3662[13], Q4_chk[13];
    for (int i = 0; i < 13; i++) { bi_from_str(&Q4[i], Q4_STR[i]); bi_from_str(&Q4_sh3662[i], Q4_SH3662_STR[i]); }
    BigInt DQ[7], DQ_sh5[7], DQ_chk[7];
    for (int i = 0; i < 7; i++) { bi_from_str(&DQ[i], DQ_STR[i]); bi_from_str(&DQ_sh5[i], DQ_SH5_STR[i]); }

    /* THEOREM 1: Shift certificates + full Hermite-Sylvester signatures for n = 3..7 */
    poly_shift_bi(PH4_chk, PH4, 18, 5);
    for (int i = 0; i < 18; i++) {
        if (bi_cmp(&PH4_chk[i], &PH4_sh5[i]) != 0 || PH4_sh5[i].sign <= 0) fails++;
    }
    poly_shift_bi(PH5_chk, PH5, 31, 8);
    for (int i = 0; i < 31; i++) {
        if (bi_cmp(&PH5_chk[i], &PH5_sh8[i]) != 0 || PH5_sh8[i].sign <= 0) fails++;
    }

    static BigInt S3[26][26], C3[26][26], C4[26][26], S4[26][26];
    build_S(3, 20, S3);
    int exp_nc[8] = {0, 0, 0, 0, 1, 1, 1, 2};
    for (int n = 3; n <= 7; n++) {
        BigInt poly[10];
        for (int j = 0; j < n; j++) bi_copy(&poly[j], &S3[n][n - j]);
        int nc = full_hermite_neg_inertia(poly, n - 1);
        int target = exp_nc[n];
        if (corrupt_case == 1 && n == 7) target = 1;
        if (nc != target) fails++;
    }

    /* THEOREM 2: Exact quartic transition Q4(n) < 0 on 5..3661, Q4(3662) > 0, shifts > 0 */
    BigInt q_val;
    for (int n = 5; n <= 3661; n++) {
        poly_eval_bi(&q_val, Q4, 13, (int64_t)n);
        if (corrupt_case == 2 && n == 3661) bi_neg(&q_val);
        if (q_val.sign >= 0) { fails++; break; }
    }
    poly_eval_bi(&q_val, Q4, 13, 3662);
    if (q_val.sign <= 0) fails++;
    poly_shift_bi(Q4_chk, Q4, 13, 3662);
    for (int i = 0; i < 13; i++) {
        if (bi_cmp(&Q4_chk[i], &Q4_sh3662[i]) != 0 || Q4_sh3662[i].sign <= 0) fails++;
    }
    poly_shift_bi(DQ_chk, DQ, 7, 5);
    for (int i = 0; i < 7; i++) {
        if (bi_cmp(&DQ_chk[i], &DQ_sh5[i]) != 0 || DQ_sh5[i].sign <= 0) fails++;
    }

    /* THEOREM 3: Exact [x^5] H_3^{C,(r)} vs Lemma 1.1 for r = 1..8 & F1*F3 > r*F2^2 */
    int64_t A_c[8] = {72, 276, 282, 129, 282, 357, 162, 24};
    int64_t B_c[9] = {144, 552, 660, 142, -270, -268, -96, -2, 2};
    BigInt A_bi[8], B_bi[9];
    for (int i = 0; i < 8; i++) bi_from_i64(&A_bi[i], A_c[i]);
    for (int i = 0; i < 9; i++) bi_from_i64(&B_bi[i], B_c[i]);

    for (int r = 1; r <= 8; r++) {
        static BigInt Cr[26][26];
        build_C(r, 5, Cr);
        /* Extract [x^5] of 3x3 determinant of polynomials M[i][j] = Cr[i+j+1][0..5] */
        BigInt det5;
        bi_zero(&det5);
        int perms[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
        int psgn[6] = {1, -1, -1, 1, 1, -1};
        for (int p = 0; p < 6; p++) {
            int n0 = 1 + perms[p][0], n1 = 2 + perms[p][1], n2 = 3 + perms[p][2];
            for (int k0 = 1; k0 <= 3; k0++) {
                for (int k1 = 1; k1 <= 3; k1++) {
                    int k2 = 5 - k0 - k1;
                    if (k2 < 1 || k2 > 3) continue;
                    BigInt pr;
                    bi_mul(&pr, &Cr[n0][k0], &Cr[n1][k1]);
                    bi_mul(&pr, &pr, &Cr[n2][k2]);
                    if (psgn[p] < 0) bi_neg(&pr);
                    bi_add(&det5, &det5, &pr);
                }
            }
        }
        BigInt F1, F2, F3, Ar, Br, lhs, rhs, num, den, cf5;
        bi_fact(&F1, r - 1);
        bi_fact(&F2, 2 * r - 1);
        bi_fact(&F3, 3 * r - 1);
        poly_eval_bi(&Ar, A_bi, 8, r);
        poly_eval_bi(&Br, B_bi, 9, r);
        bi_mul(&lhs, &Ar, &F1); bi_mul(&lhs, &lhs, &F3);
        bi_mul(&rhs, &Br, &F2); bi_mul(&rhs, &rhs, &F2);
        bi_sub(&num, &lhs, &rhs);
        bi_mul(&num, &num, &F1);
        int64_t d64 = 2LL * r * (r + 1) * (r + 1) * (r + 2) * (r + 2) * (r + 3);
        bi_from_i64(&den, d64);
        bi_div_exact(&cf5, &num, &den);
        if (corrupt_case == 3 && r == 3) bi_neg(&cf5);
        if (bi_cmp(&det5, &cf5) != 0) fails++;
        /* Check F1*F3 > r*F2^2 */
        bi_mul(&lhs, &F1, &F3);
        bi_mul(&rhs, &F2, &F2); bi_mul_i64(&rhs, &rhs, r);
        if (bi_cmp(&lhs, &rhs) <= 0) fails++;
    }

    /* THEOREM 4: Exact Hurwitz matrix Bareiss check for r = 3 (n = 2..16) and r = 4 (c_{4,7}, s_{4,17}) */
    build_C(3, 16, C3);
    for (int n = 2; n <= 16; n++) {
        BigInt ps[20], pc[20];
        for (int j = 0; j < n; j++) {
            bi_copy(&ps[j], &S3[n][n - j]);
            bi_copy(&pc[j], &C3[n][n - j]);
        }
        if (!hurwitz_check_exact(ps, n - 1, NULL)) fails++;
        if (!hurwitz_check_exact(pc, n - 1, NULL)) fails++;
    }
    build_C(4, 7, C4);
    for (int n = 2; n <= 6; n++) {
        BigInt pc[10];
        for (int j = 0; j < n; j++) bi_copy(&pc[j], &C4[n][n - j]);
        if (!hurwitz_check_exact(pc, n - 1, NULL)) fails++;
    }
    {
        BigInt pc7[10];
        int fk = 0;
        for (int j = 0; j < 7; j++) bi_copy(&pc7[j], &C4[7][7 - j]);
        int ok = hurwitz_check_exact(pc7, 6, &fk);
        if (corrupt_case == 4) ok = 1;
        if (ok || fk != 5) fails++;
    }
    build_S(4, 17, S4);
    for (int n = 2; n <= 16; n++) {
        BigInt ps[20];
        for (int j = 0; j < n; j++) bi_copy(&ps[j], &S4[n][n - j]);
        if (!hurwitz_check_exact(ps, n - 1, NULL)) fails++;
    }
    {
        BigInt ps17[20];
        int fk = 0;
        for (int j = 0; j < 17; j++) bi_copy(&ps17[j], &S4[17][17 - j]);
        int ok = hurwitz_check_exact(ps17, 16, &fk);
        if (ok || fk != 12) fails++;
    }

    return fails;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) neg_mode = 1;
    }
    if (neg_mode) {
        int caught = 0;
        for (int c = 1; c <= 4; c++) {
            int f = run_verification(c);
            if (f > 0) caught++;
            printf("NEG_CASE_%d: CAUGHT=%d (fails=%d)\n", c, f > 0 ? 1 : 0, f);
        }
        printf("NEGATIVE_CONTROL_SUMMARY: %d/4 CAUGHT\n", caught);
        return (caught == 4) ? 1 : 0;
    }
    int fails = run_verification(0);
    if (fails != 0) {
        printf("C_VERIFICATION_FAILED: fails=%d\n", fails);
        return 1;
    }
    printf("THM1_C_PASS: PH4(m+5)>0 (18 terms), PH5(m+8)>0 (31 terms), full Hermite sigs n=3..7 (0,1,1,1,2)\n");
    printf("THM2_C_PASS: Q4(n)<0 on 5..3661, Q4(3662)>0, Q4(m+3662)>0 (13 terms), Dq(m+5)>0 (7 terms)\n");
    printf("THM3_C_PASS: [x^5] H_3^C exact match r=1..8 and F1*F3 > r*F2^2\n");
    printf("THM4_C_PASS: Hurwitz Bareiss minors > 0 for c_{3,n}, s_{3,n} (n=2..16); minimal r=4 fails c_{4,7} (k=5) & s_{4,17} (k=12)\n");
    printf("ALL_CHECKS_PASSED\n");
    return 0;
}
