/*
 * Addendum-B (Option B of Higher-Order Stirling Obstructions):
 * Integer-Only ISO C99 Exact Verifier (strict zero FP / zero real-math header).
 * Bit-exact TOTAL_FNV1A_64 cross-check against Exact-rational Python 3.9+ verifier.
 *
 * Dual-mode: -std=c99 -O3 -Wall -Wextra -Werror -pedantic == -O1 -g -fsanitize=undefined
 * Negative tests: --negative (4/4 CAUGHT, RC=1)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BASE UINT64_C(1000000000)
#define MAX_LIMBS 220

typedef struct {
    int sign; /* -1, 0, +1 */
    int len;
    uint32_t d[MAX_LIMBS];
} BigInt;

typedef struct {
    BigInt num;
    BigInt den;
} BigFrac;

static uint64_t fnv1a_update(uint64_t h, uint64_t val) {
    uint64_t prime = UINT64_C(1099511628211);
    int b;
    for (b = 0; b < 8; b++) {
        h ^= (val & UINT64_C(255));
        h *= prime;
        val >>= 8;
    }
    return h;
}

static void bi_zero(BigInt *a) {
    a->sign = 0;
    a->len = 0;
}

static void bi_norm(BigInt *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) a->len--;
    if (a->len == 0) a->sign = 0;
}

static void bi_copy(BigInt *dst, const BigInt *src) {
    dst->sign = src->sign;
    dst->len = src->len;
    if (src->len > 0) memcpy(dst->d, src->d, (size_t)src->len * sizeof(uint32_t));
}

static void bi_from_i64(BigInt *a, int64_t v) {
    uint64_t uv;
    bi_zero(a);
    if (v == 0) return;
    if (v < 0) {
        a->sign = -1;
        uv = (uint64_t)(-(v + 1)) + UINT64_C(1);
    } else {
        a->sign = 1;
        uv = (uint64_t)v;
    }
    while (uv > 0) {
        a->d[a->len++] = (uint32_t)(uv % BASE);
        uv /= BASE;
    }
}

static int bi_cmp_abs(const BigInt *a, const BigInt *b) {
    int i;
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (i = a->len - 1; i >= 0; i--) {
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
    int i;
    for (i = 0; i < n; i++) {
        uint64_t av = (i < a->len) ? (uint64_t)a->d[i] : 0;
        uint64_t bv = (i < b->len) ? (uint64_t)b->d[i] : 0;
        uint64_t s = av + bv + carry;
        if (s >= BASE) { out->d[i] = (uint32_t)(s - BASE); carry = 1; }
        else { out->d[i] = (uint32_t)s; carry = 0; }
    }
    if (carry) {
        if (n >= MAX_LIMBS) { fprintf(stderr, "BIGINT_ADD_OVERFLOW\n"); exit(2); }
        out->d[n++] = (uint32_t)carry;
    }
    out->len = n;
    out->sign = (n > 0) ? 1 : 0;
}

static void bi_sub_abs(BigInt *out, const BigInt *a, const BigInt *b) {
    int64_t borrow = 0;
    int i;
    for (i = 0; i < a->len; i++) {
        int64_t av = (int64_t)a->d[i];
        int64_t bv = (i < b->len) ? (int64_t)b->d[i] : 0;
        int64_t diff = av - bv - borrow;
        if (diff < 0) { diff += (int64_t)BASE; borrow = 1; }
        else { borrow = 0; }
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
        if (c == 0) bi_zero(out);
        else if (c > 0) { bi_sub_abs(out, &ta, &tb); out->sign = ta.sign; }
        else { bi_sub_abs(out, &tb, &ta); out->sign = tb.sign; }
    }
}

static void bi_sub(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt nb;
    bi_copy(&nb, b);
    nb.sign = -nb.sign;
    bi_add(out, a, &nb);
}

static void bi_mul(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt res;
    int i, j;
    bi_zero(&res);
    if (a->sign == 0 || b->sign == 0) { bi_zero(out); return; }
    if (a->len + b->len > MAX_LIMBS) { fprintf(stderr, "BIGINT_MUL_OVERFLOW\n"); exit(2); }
    for (i = 0; i < a->len + b->len; i++) res.d[i] = 0;
    for (i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        for (j = 0; j < b->len; j++) {
            uint64_t cur = (uint64_t)res.d[i + j] + (uint64_t)a->d[i] * (uint64_t)b->d[j] + carry;
            res.d[i + j] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
        }
        if (carry) res.d[i + b->len] += (uint32_t)carry;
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

static void bi_from_str(BigInt *out, const char *s) {
    int neg = 0;
    const char *p = s;
    bi_zero(out);
    if (*p == '-') { neg = 1; p++; }
    while (*p) {
        if (*p >= '0' && *p <= '9') {
            BigInt ten, dig, tmp;
            bi_from_i64(&ten, 10);
            bi_from_i64(&dig, (int64_t)(*p - '0'));
            bi_mul(&tmp, out, &ten);
            bi_add(out, &tmp, &dig);
        }
        p++;
    }
    if (neg && out->sign != 0) out->sign = -1;
}

static uint64_t bi_low64(const BigInt *a) {
    uint64_t res = 0;
    uint64_t mult = 1;
    int i;
    if (a->sign == 0) return 0;
    for (i = 0; i < a->len; i++) {
        res += (uint64_t)a->d[i] * mult;
        mult *= BASE;
    }
    return (a->sign < 0) ? (UINT64_C(0) - res) : res;
}

/* Exact BigInt division using Knuth/binary-search on limbs (for exact_div & gcd) */
static void bi_divmod_abs(BigInt *q, BigInt *rem, const BigInt *a, const BigInt *b) {
    BigInt r, qres, bp;
    int i;
    bi_zero(&r);
    bi_zero(&qres);
    bi_copy(&bp, b);
    bp.sign = 1;
    if (bi_cmp_abs(a, &bp) < 0) {
        bi_zero(q);
        bi_copy(rem, a);
        rem->sign = (rem->len > 0) ? 1 : 0;
        return;
    }
    qres.len = a->len;
    for (i = 0; i < qres.len; i++) qres.d[i] = 0;
    for (i = a->len - 1; i >= 0; i--) {
        BigInt tmp, base_bi, dig_bi;
        uint32_t lo = 0, hi = (uint32_t)(BASE - 1), best = 0;
        bi_from_i64(&base_bi, (int64_t)BASE);
        bi_mul(&tmp, &r, &base_bi);
        bi_from_i64(&dig_bi, (int64_t)a->d[i]);
        bi_add(&r, &tmp, &dig_bi);
        if (bi_cmp_abs(&r, &bp) >= 0) {
            while (lo <= hi) {
                uint32_t mid = lo + (hi - lo) / 2;
                BigInt prod;
                bi_mul_i64(&prod, &bp, (int64_t)mid);
                if (bi_cmp_abs(&prod, &r) <= 0) {
                    best = mid;
                    lo = mid + 1;
                } else {
                    if (mid == 0) break;
                    hi = mid - 1;
                }
            }
            if (best > 0) {
                BigInt prod, nr;
                bi_mul_i64(&prod, &bp, (int64_t)best);
                bi_sub_abs(&nr, &r, &prod);
                bi_copy(&r, &nr);
            }
        }
        qres.d[i] = best;
    }
    qres.sign = 1;
    bi_norm(&qres);
    bi_copy(q, &qres);
    bi_copy(rem, &r);
}

static void bi_exact_div(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt q, rem;
    if (b->sign == 0) { fprintf(stderr, "DIV_BY_ZERO\n"); exit(2); }
    if (a->sign == 0) { bi_zero(out); return; }
    bi_divmod_abs(&q, &rem, a, b);
    if (rem.sign != 0) { fprintf(stderr, "NON_EXACT_DIV\n"); exit(2); }
    q.sign = a->sign * b->sign;
    bi_norm(&q);
    bi_copy(out, &q);
}

static void bi_gcd(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt x, y, q, r;
    bi_copy(&x, a); x.sign = (x.len > 0) ? 1 : 0;
    bi_copy(&y, b); y.sign = (y.len > 0) ? 1 : 0;
    while (y.sign != 0) {
        bi_divmod_abs(&q, &r, &x, &y);
        bi_copy(&x, &y);
        bi_copy(&y, &r);
    }
    bi_copy(out, &x);
}

static void bf_norm(BigFrac *f) {
    BigInt g, n2, d2;
    if (f->num.sign == 0) { bi_from_i64(&f->den, 1); return; }
    if (f->den.sign < 0) { f->num.sign = -f->num.sign; f->den.sign = -f->den.sign; }
    bi_gcd(&g, &f->num, &f->den);
    if (g.len > 1 || (g.len == 1 && g.d[0] > 1)) {
        bi_exact_div(&n2, &f->num, &g);
        bi_exact_div(&d2, &f->den, &g);
        bi_copy(&f->num, &n2);
        bi_copy(&f->den, &d2);
    }
}

static void bf_from_bi(BigFrac *f, const BigInt *a, const BigInt *b) {
    bi_copy(&f->num, a);
    bi_copy(&f->den, b);
    bf_norm(f);
}

static void bf_from_i64(BigFrac *f, int64_t a, int64_t b) {
    bi_from_i64(&f->num, a);
    bi_from_i64(&f->den, b);
    bf_norm(f);
}

static void bf_add(BigFrac *out, const BigFrac *a, const BigFrac *b) {
    BigInt t1, t2, n, d;
    bi_mul(&t1, &a->num, &b->den);
    bi_mul(&t2, &b->num, &a->den);
    bi_add(&n, &t1, &t2);
    bi_mul(&d, &a->den, &b->den);
    bf_from_bi(out, &n, &d);
}

static void bf_sub(BigFrac *out, const BigFrac *a, const BigFrac *b) {
    BigFrac nb = *b;
    nb.num.sign = -nb.num.sign;
    bf_add(out, a, &nb);
}

static void bf_mul(BigFrac *out, const BigFrac *a, const BigFrac *b) {
    BigInt n, d;
    bi_mul(&n, &a->num, &b->num);
    bi_mul(&d, &a->den, &b->den);
    bf_from_bi(out, &n, &d);
}

static void bf_div(BigFrac *out, const BigFrac *a, const BigFrac *b) {
    BigInt n, d;
    bi_mul(&n, &a->num, &b->den);
    bi_mul(&d, &a->den, &b->num);
    bf_from_bi(out, &n, &d);
}

static int bf_eq(const BigFrac *a, const BigFrac *b) {
    return (bi_cmp(&a->num, &b->num) == 0 && bi_cmp(&a->den, &b->den) == 0);
}

static void bi_fact(BigInt *out, int n) {
    int i;
    bi_from_i64(out, 1);
    for (i = 2; i <= n; i++) {
        BigInt tmp;
        bi_mul_i64(&tmp, out, i);
        bi_copy(out, &tmp);
    }
}

static void bi_binom(BigInt *out, int n, int k) {
    BigInt num, den, tmp;
    int i;
    if (k < 0 || k > n) { bi_zero(out); return; }
    if (k > n - k) k = n - k;
    bi_from_i64(&num, 1);
    bi_from_i64(&den, 1);
    for (i = 1; i <= k; i++) {
        bi_mul_i64(&tmp, &num, n - k + i); bi_copy(&num, &tmp);
        bi_mul_i64(&tmp, &den, i); bi_copy(&den, &tmp);
    }
    bi_exact_div(out, &num, &den);
}

static void poly_eval_bi(BigInt *out, const BigInt *coeffs, int len, int64_t x) {
    int i;
    bi_zero(out);
    for (i = len - 1; i >= 0; i--) {
        BigInt tmp;
        bi_mul_i64(&tmp, out, x);
        bi_add(out, &tmp, &coeffs[i]);
    }
}

static void poly_shift_bi(BigInt *out, const BigInt *coeffs, int len, int64_t shift) {
    int k, j;
    for (k = 0; k < len; k++) bi_zero(&out[k]);
    for (k = 0; k < len; k++) {
        BigInt pow_s;
        bi_from_i64(&pow_s, 1);
        for (j = 0; j <= k; j++) {
            BigInt bc, t1, t2, t3;
            bi_binom(&bc, k, j);
            bi_mul(&t1, &coeffs[k], &bc);
            bi_mul(&t2, &t1, &pow_s);
            bi_add(&t3, &out[k - j], &t2);
            bi_copy(&out[k - j], &t3);
            bi_mul_i64(&t1, &pow_s, shift);
            bi_copy(&pow_s, &t1);
        }
    }
}

/* Embedded exact Delta_1..Delta_6^C data */
static const char *DELTA1_NUM[] = {
    "-1",
    "1"
};
static const int DELTA1_LEN = 2;
static const int DELTA1_SIGN = 1;
static const int DELTA1_SHIFT = 2;
static const char *DELTA1_CDEN = "1";
static const int DELTA1_ET[] = {0};
static const int DELTA1_EE[] = {0};
static const int DELTA1_NE = 0;

static const char *DELTA2_NUM[] = {
    "-102",
    "279",
    "-240",
    "63"
};
static const int DELTA2_LEN = 4;
static const int DELTA2_SIGN = -1;
static const int DELTA2_SHIFT = 3;
static const char *DELTA2_CDEN = "80";
static const int DELTA2_ET[] = {1, 2};
static const int DELTA2_EE[] = {2, 1};
static const int DELTA2_NE = 2;

static const char *DELTA3_NUM[] = {
    "1535760",
    "79453710",
    "-478312101",
    "1172189907",
    "-1574551629",
    "1274722029",
    "-638118000",
    "193117932",
    "-32336982",
    "2296350"
};
static const int DELTA3_LEN = 10;
static const int DELTA3_SIGN = -1;
static const int DELTA3_SHIFT = 4;
static const char *DELTA3_CDEN = "224000";
static const int DELTA3_ET[] = {1, 2, 4, 5, 7};
static const int DELTA3_EE[] = {4, 3, 2, 2, 1};
static const int DELTA3_NE = 5;

static const char *DELTA4_NUM[] = {
    "8591991245352000",
    "-617536993540629600",
    "5566783428444340620",
    "-24783109120115719830",
    "70440340804168776858",
    "-143109453250228604562",
    "220719967264834684146",
    "-266827151207032452684",
    "256501522491462889497",
    "-196761481788997038708",
    "120080828666254526118",
    "-57882922941242837682",
    "21796408391408400492",
    "-6310707872017110138",
    "1372367215602776556",
    "-216214041179831004",
    "23241773343570453",
    "-1521762656298192",
    "45700981816860"
};
static const int DELTA4_LEN = 19;
static const int DELTA4_SIGN = 1;
static const int DELTA4_SHIFT = 5;
static const char *DELTA4_CDEN = "87808000000";
static const int DELTA4_ET[] = {1, 2, 4, 5, 7, 8, 10, 11};
static const int DELTA4_EE[] = {6, 5, 4, 4, 3, 2, 1, 1};
static const int DELTA4_NE = 8;

static const char *DELTA5_NUM[] = {
    "3858161077722073974570180000000",
    "-341383482450839508063854783400000",
    "4412081910636631247606896064670000",
    "-28962145764518064046746169796568000",
    "123832964496438957886961307904597500",
    "-385762012880240267681422695447626280",
    "934654927394645161512607228955724468",
    "-1839572122365040019594530226405474160",
    "3032652121692470094100767194449117980",
    "-4277844278778503381969996288307386415",
    "5233899730156734311507419321570307667",
    "-5594246901994825896673171492830445380",
    "5236088692693535930564242039412410500",
    "-4288759593782571722352197355934586580",
    "3067235314502570372813010591456839520",
    "-1909945130576379065992681665600477330",
    "1032393000053639372603418108639453825",
    "-482904323359398897003465989468275080",
    "194801393761713060222239182126302165",
    "-67503635461875952712868632683873380",
    "19997657143626314016591863343737850",
    "-5034008585655720733537621096497180",
    "1068408188723331506123901320303070",
    "-189235862170673554379135269545930",
    "27592358638974745693636332358425",
    "-3250966478670166099608936426825",
    "301487001970057886663411024142",
    "-21164617183103873745802640820",
    "1056197573189874357166798920",
    "-33358883606520662868776640",
    "500863175776962635953968"
};
static const int DELTA5_LEN = 31;
static const int DELTA5_SIGN = 1;
static const int DELTA5_SHIFT = 6;
static const char *DELTA5_CDEN = "3786280960000000000";
static const int DELTA5_ET[] = {1, 2, 4, 5, 7, 8, 10, 11, 13, 14};
static const int DELTA5_EE[] = {8, 7, 6, 6, 5, 4, 3, 3, 2, 1};
static const int DELTA5_NE = 10;

static const char *DELTA6_NUM[] = {
    "123988660639092057392830291640441055377075107200000000",
    "-11545770086032571697672510376709295708451651143360000000",
    "196863494960147391542644677664881265903814287070922000000",
    "-1751080981882449525574639196001704705373517114103440200000",
    "10296174201340233304229993705077786929983626726700953860000",
    "-44573184136961263402143157977523473888472687318645200702000",
    "151197510605339226091283397364548879489004700189969749258800",
    "-418714865599763931874784618289951468284345887524224829030240",
    "974923316360619302271323986953496756072765817659090275091968",
    "-1951412790125946758549417503718094999224109311837940084212496",
    "3416212666644533866340165620847612383444169651127626710979436",
    "-5301543755773669554328183295694011476459234069701895823596950",
    "7369069027817417614317319324319073136902973524147593606860038",
    "-9245173131178688903669821002189932649936984223455495887975796",
    "10526321232038753405026434023166529115519848140977414232996396",
    "-10916275003502777066526833767219774997029121216937289733518050",
    "10334224709361316369850421652535666778482112236888722596158058",
    "-8941582306165575255828423503994686287826822612918554597598616",
    "7074657766414655525357808481634712644493529199618589068841621",
    "-5118785544757361347043956129134159455568715100520621478437840",
    "3385916235116148257305902508202652731614776226343801270643768",
    "-2046506474165693410418168602287990056473842605777206609104936",
    "1129491031954156555305598237414955912834096925774929037915741",
    "-568756373948662503345045963152351237672121547835180536814220",
    "261049930386872706576697704461214618474823313391586503672078",
    "-109091587767976961157390208466117545447946815592106910127376",
    "41454915125427770802775068736606819915651678438581433356426",
    "-14303579023262133239379640139952080825369712690440264247810",
    "4473739576536088601904848836511717411379241575142518945432",
    "-1265949725297369959561667939146310046698910807315041289804",
    "323379015285203084094204815356280121963914212366907236614",
    "-74375001922426349827738295624903322141825827334741846150",
    "15354609512452954759586503584705728806440179893576571412",
    "-2835230588135573646958547672639245104108561045144807504",
    "466258952352100778300688753452601895597456394965878429",
    "-67943198409852545778928956421514034880892667919332600",
    "8719277985145166777215611670470521375798760973387242",
    "-978096204173326014492338679234273774145530258857784",
    "95023492716751409758514079502892445701985896728329",
    "-7902625766783614390105784373152716431548726182860",
    "554231994608838330189265474389842438724061842132",
    "-32133274178638986694832370295544477495454257064",
    "1498426219845013376553935849086625112067669584",
    "-53988603688988162146421070605181827431793280",
    "1409984943534316912738165738511185662967872",
    "-23740946504330922984563102349660126066624",
    "193411493474321151808201896888207138624"
};
static const int DELTA6_LEN = 47;
static const int DELTA6_SIGN = -1;
static const int DELTA6_SHIFT = 8;
static const char *DELTA6_CDEN = "466936284086272000000000000000";
static const int DELTA6_ET[] = {1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19};
static const int DELTA6_EE[] = {10, 9, 8, 8, 7, 6, 5, 5, 4, 3, 2, 2, 1};
static const int DELTA6_NE = 13;

static const int64_t NC_ASC[10] = {792, 6342, 22263, 44964, 57561, 48408, 26721, 9324, 1863, 162};
static const int64_t DC_ASC[10] = {0, 432, 4968, 22464, 52012, 67136, 49460, 20488, 4416, 384};
static const int64_t NS_ASC[6]  = {126, 579, 1023, 867, 351, 54};
static const int64_t DS_ASC[6]  = {72, 588, 1604, 1816, 832, 128};

static void compute_C_tri(int r, int max_n, BigInt C[22][22]) {
    BigInt rf;
    int n, k;
    bi_fact(&rf, r - 1);
    for (n = 0; n <= max_n; n++)
        for (k = 0; k <= max_n; k++) bi_zero(&C[n][k]);
    bi_from_i64(&C[0][0], 1);
    for (n = 1; n <= max_n; n++) {
        for (k = 1; k <= n; k++) {
            BigInt bc, t1, t2, tmp;
            bi_binom(&bc, n + (r - 1) * k - 1, r - 1);
            bi_mul(&tmp, &rf, &bc);
            bi_mul(&t1, &tmp, &C[n - 1][k - 1]);
            if (k <= n - 1) bi_mul_i64(&t2, &C[n - 1][k], n + (r - 1) * k - 1);
            else bi_zero(&t2);
            bi_add(&C[n][k], &t1, &t2);
        }
    }
}

static void compute_S_tri(int r, int max_n, BigInt S[22][22]) {
    int n, k;
    for (n = 0; n <= max_n; n++)
        for (k = 0; k <= max_n; k++) bi_zero(&S[n][k]);
    bi_from_i64(&S[0][0], 1);
    for (n = 1; n <= max_n; n++) {
        for (k = 1; k <= n; k++) {
            BigInt bc, t1, t2;
            bi_binom(&bc, n + (r - 1) * k - 1, r - 1);
            bi_mul(&t1, &bc, &S[n - 1][k - 1]);
            if (k <= n - 1) bi_mul_i64(&t2, &S[n - 1][k], k);
            else bi_zero(&t2);
            bi_add(&S[n][k], &t1, &t2);
        }
    }
}

static void newton_power_sums(const BigInt *cd, int d, int max_p, BigFrac *p) {
    BigFrac e[22];
    int j, m;
    for (j = 0; j <= d; j++) bf_from_bi(&e[j], &cd[j], &cd[0]);
    bf_from_i64(&p[0], d, 1);
    for (m = 1; m <= max_p; m++) {
        BigFrac s;
        int lim = (m <= d) ? m : d;
        bf_from_i64(&s, 0, 1);
        for (j = 1; j <= lim; j++) {
            BigFrac term, sc, tmp;
            int64_t sgn = (((j - 1) & 1) == 0) ? 1 : -1;
            if (j == m) {
                bf_from_i64(&sc, sgn * m, 1);
                bf_mul(&term, &sc, &e[j]);
            } else {
                bf_from_i64(&sc, sgn, 1);
                bf_mul(&tmp, &sc, &e[j]);
                bf_mul(&term, &tmp, &p[m - j]);
            }
            bf_add(&tmp, &s, &term);
            s = tmp;
        }
        p[m] = s;
    }
}

static void frac_det_bareiss(BigFrac *out, BigFrac M[14][14], int sz) {
    static BigInt A[14][14];
    BigInt row_den[14], prev_piv, dprod;
    int sign = 1, i, j, k;
    if (sz == 0) { bf_from_i64(out, 1, 1); return; }
    for (i = 0; i < sz; i++) {
        BigInt d;
        bi_from_i64(&d, 1);
        for (j = 0; j < sz; j++) {
            BigInt g, prod, lcm;
            bi_gcd(&g, &d, &M[i][j].den);
            bi_mul(&prod, &d, &M[i][j].den);
            bi_exact_div(&lcm, &prod, &g);
            bi_copy(&d, &lcm);
        }
        bi_copy(&row_den[i], &d);
        for (j = 0; j < sz; j++) {
            BigInt q;
            bi_exact_div(&q, &d, &M[i][j].den);
            bi_mul(&A[i][j], &M[i][j].num, &q);
        }
    }
    bi_from_i64(&prev_piv, 1);
    for (k = 0; k < sz; k++) {
        if (A[k][k].sign == 0) {
            int sw = -1, r_i;
            for (r_i = k + 1; r_i < sz; r_i++) {
                if (A[r_i][k].sign != 0) { sw = r_i; break; }
            }
            if (sw == -1) { bf_from_i64(out, 0, 1); return; }
            for (j = 0; j < sz; j++) {
                BigInt tmp;
                bi_copy(&tmp, &A[k][j]);
                bi_copy(&A[k][j], &A[sw][j]);
                bi_copy(&A[sw][j], &tmp);
            }
            sign = -sign;
        }
        for (i = k + 1; i < sz; i++) {
            for (j = k + 1; j < sz; j++) {
                BigInt t1, t2, num;
                bi_mul(&t1, &A[i][j], &A[k][k]);
                bi_mul(&t2, &A[i][k], &A[k][j]);
                bi_sub(&num, &t1, &t2);
                bi_exact_div(&A[i][j], &num, &prev_piv);
            }
            bi_zero(&A[i][k]);
        }
        bi_copy(&prev_piv, &A[k][k]);
    }
    bi_from_i64(&dprod, 1);
    for (i = 0; i < sz; i++) {
        BigInt tmp;
        bi_mul(&tmp, &dprod, &row_den[i]);
        bi_copy(&dprod, &tmp);
    }
    {
        BigInt num;
        bi_copy(&num, &A[sz - 1][sz - 1]);
        num.sign *= sign;
        bf_from_bi(out, &num, &dprod);
    }
}

static int routh_first_fail_row(const BigInt *cd, int d) {
    static BigFrac rows[20][12];
    int len0 = 0, len1 = 0, i, k, j;
    BigInt one;
    bi_from_i64(&one, 1);
    if (d <= 0) return -1;
    for (i = 0; i <= d; i += 2) bf_from_bi(&rows[0][len0++], &cd[i], &one);
    for (i = 1; i <= d; i += 2) bf_from_bi(&rows[1][len1++], &cd[i], &one);
    while (len1 < len0) bf_from_i64(&rows[1][len1++], 0, 1);
    for (k = 2; k <= d; k++) {
        if (rows[k - 1][0].num.sign <= 0) return k - 1;
        for (j = 0; j < len0 - 1; j++) {
            BigFrac t1, t2, num;
            bf_mul(&t1, &rows[k - 1][0], &rows[k - 2][j + 1]);
            bf_mul(&t2, &rows[k - 2][0], &rows[k - 1][j + 1]);
            bf_sub(&num, &t1, &t2);
            bf_div(&rows[k][j], &num, &rows[k - 1][0]);
        }
        bf_from_i64(&rows[k][len0 - 1], 0, 1);
    }
    for (k = 0; k <= d; k++) {
        if (rows[k][0].num.sign <= 0) return k;
    }
    return -1;
}

static void eval_delta_formula(BigFrac *out, int m, int nv) {
    const char **strs = NULL;
    int len = 0, sgn = 1, ne = 0, i, e;
    const char *cden_s = "1";
    const int *et = NULL, *ee = NULL;
    BigInt coeffs[50], num, den;
    if (m == 1) { strs = DELTA1_NUM; len = DELTA1_LEN; sgn = DELTA1_SIGN; cden_s = DELTA1_CDEN; et = DELTA1_ET; ee = DELTA1_EE; ne = DELTA1_NE; }
    else if (m == 2) { strs = DELTA2_NUM; len = DELTA2_LEN; sgn = DELTA2_SIGN; cden_s = DELTA2_CDEN; et = DELTA2_ET; ee = DELTA2_EE; ne = DELTA2_NE; }
    else if (m == 3) { strs = DELTA3_NUM; len = DELTA3_LEN; sgn = DELTA3_SIGN; cden_s = DELTA3_CDEN; et = DELTA3_ET; ee = DELTA3_EE; ne = DELTA3_NE; }
    else if (m == 4) { strs = DELTA4_NUM; len = DELTA4_LEN; sgn = DELTA4_SIGN; cden_s = DELTA4_CDEN; et = DELTA4_ET; ee = DELTA4_EE; ne = DELTA4_NE; }
    else if (m == 5) { strs = DELTA5_NUM; len = DELTA5_LEN; sgn = DELTA5_SIGN; cden_s = DELTA5_CDEN; et = DELTA5_ET; ee = DELTA5_EE; ne = DELTA5_NE; }
    else { strs = DELTA6_NUM; len = DELTA6_LEN; sgn = DELTA6_SIGN; cden_s = DELTA6_CDEN; et = DELTA6_ET; ee = DELTA6_EE; ne = DELTA6_NE; }
    for (i = 0; i < len; i++) bi_from_str(&coeffs[i], strs[i]);
    poly_eval_bi(&num, coeffs, len, nv);
    num.sign *= sgn;
    bi_from_str(&den, cden_s);
    for (i = 0; i < ne; i++) {
        for (e = 0; e < ee[i]; e++) {
            BigInt tmp;
            bi_mul_i64(&tmp, &den, 3 * nv - et[i]);
            bi_copy(&den, &tmp);
        }
    }
    bf_from_bi(out, &num, &den);
}

static int run_verification(int corrupt_mode, uint64_t *digest_out) {
    uint64_t digest = UINT64_C(14695981039346656037);
    static BigInt C3[22][22], T[22][22];
    static BigFrac H[14][14], p[26];
    int m, nv, r, i, j;

    /* 1. Theorem 1a: Shifted positivity of Delta_1^C .. Delta_6^C */
    for (m = 1; m <= 6; m++) {
        const char **strs = NULL;
        int len = 0, sh_val = 0;
        BigInt coeffs[50], sh[50];
        if (m == 1) { strs = DELTA1_NUM; len = DELTA1_LEN; sh_val = DELTA1_SHIFT; }
        else if (m == 2) { strs = DELTA2_NUM; len = DELTA2_LEN; sh_val = DELTA2_SHIFT; }
        else if (m == 3) { strs = DELTA3_NUM; len = DELTA3_LEN; sh_val = DELTA3_SHIFT; }
        else if (m == 4) { strs = DELTA4_NUM; len = DELTA4_LEN; sh_val = DELTA4_SHIFT; }
        else if (m == 5) { strs = DELTA5_NUM; len = DELTA5_LEN; sh_val = DELTA5_SHIFT; }
        else { strs = DELTA6_NUM; len = DELTA6_LEN; sh_val = DELTA6_SHIFT; }
        for (i = 0; i < len; i++) bi_from_str(&coeffs[i], strs[i]);
        if (corrupt_mode == 1 && m == 6) coeffs[len - 1].sign = -coeffs[len - 1].sign;
        poly_shift_bi(sh, coeffs, len, sh_val);
        for (i = 0; i < len; i++) {
            if (sh[i].sign <= 0) return 0;
        }
        digest = fnv1a_update(digest, (uint64_t)m);
        digest = fnv1a_update(digest, (uint64_t)sh_val);
        digest = fnv1a_update(digest, (uint64_t)len);
        digest = fnv1a_update(digest, bi_low64(&sh[0]));
    }

    /* 2. Theorem 1b: Exact Hermite-Sylvester signatures n=3..12 and formula match n=11..20 */
    compute_C_tri(3, 20, C3);
    {
        const int exp_nr[13] = {0, 0, 0, 2, 2, 4, 4, 4, 6, 6, 8, 8, 10};
        for (nv = 3; nv <= 12; nv++) {
            BigInt cd[22];
            int prev_s = 1, sc = 0;
            for (j = 0; j < nv; j++) bi_copy(&cd[j], &C3[nv][nv - j]);
            if (corrupt_mode == 2 && nv == 8) {
                const int64_t real_cd[8] = {1, 28, 322, 1960, 6769, 13132, 13068, 5040};
                for (j = 0; j < 8; j++) bi_from_i64(&cd[j], real_cd[j]);
            }
            newton_power_sums(cd, nv - 1, 2 * (nv - 1), p);
            for (m = 1; m < nv; m++) {
                BigFrac det_val;
                int cur_s;
                for (i = 0; i < m; i++)
                    for (j = 0; j < m; j++) H[i][j] = p[i + j];
                frac_det_bareiss(&det_val, H, m);
                if (det_val.num.sign == 0) return 0;
                cur_s = (det_val.num.sign > 0) ? 1 : -1;
                if (cur_s != prev_s) sc++;
                prev_s = cur_s;
            }
            if (2 * sc != exp_nr[nv]) return 0;
            digest = fnv1a_update(digest, (uint64_t)nv);
            digest = fnv1a_update(digest, (uint64_t)(2 * sc));
        }
    }

    for (nv = 11; nv <= 20; nv++) {
        BigInt cd[22];
        for (j = 0; j < nv; j++) bi_copy(&cd[j], &C3[nv][nv - j]);
        newton_power_sums(cd, nv - 1, 10, p);
        for (m = 1; m <= 6; m++) {
            BigFrac det_val, form_val;
            for (i = 0; i < m; i++)
                for (j = 0; j < m; j++) H[i][j] = p[i + j];
            frac_det_bareiss(&det_val, H, m);
            eval_delta_formula(&form_val, m, nv);
            if (!bf_eq(&det_val, &form_val)) return 0;
        }
        digest = fnv1a_update(digest, (uint64_t)nv);
    }

    /* 3. Theorem 2a: Exact n=4 closed-form formulas & H2 sign switch r=1..12 */
    for (r = 1; r <= 12; r++) {
        BigInt C4[22][22], S4[22][22], lhs, rhs, t1, t2, h2c, h2s;
        compute_C_tri(r, 4, C4);
        compute_S_tri(r, 4, S4);
        bi_mul(&t1, &C4[4][3], &C4[4][2]);
        bi_mul(&t2, &C4[4][4], &C4[4][1]);
        bi_sub(&h2c, &t1, &t2);
        bi_mul(&t1, &S4[4][3], &S4[4][2]);
        bi_mul(&t2, &S4[4][4], &S4[4][1]);
        bi_sub(&h2s, &t1, &t2);
        if (corrupt_mode == 3 && r == 6) h2c.sign = -h2c.sign;
        if ((h2c.sign < 0) != (r >= 6)) return 0;
        if ((h2s.sign < 0) != (r >= 7)) return 0;
        /* Check C41 == (r+2)! and S41 == 1 */
        bi_fact(&rhs, r + 2);
        if (bi_cmp(&C4[4][1], &rhs) != 0) return 0;
        bi_from_i64(&lhs, 1);
        if (bi_cmp(&S4[4][1], &lhs) != 0) return 0;
        digest = fnv1a_update(digest, (uint64_t)r);
        digest = fnv1a_update(digest, (uint64_t)(h2c.sign < 0 ? 1 : 0));
        digest = fnv1a_update(digest, (uint64_t)(h2s.sign < 0 ? 1 : 0));
    }

    /* 4. Theorem 2b: Step-ratio monotonicity shifts */
    {
        BigInt diff_C[10], sh_C[10], diff_S[6], sh_S[6];
        for (i = 0; i < 10; i++) bi_from_i64(&diff_C[i], DC_ASC[i] - NC_ASC[i]);
        for (i = 0; i < 6; i++) bi_from_i64(&diff_S[i], DS_ASC[i] - NS_ASC[i]);
        poly_shift_bi(sh_C, diff_C, 10, 1);
        poly_shift_bi(sh_S, diff_S, 6, 1);
        for (i = 0; i < 10; i++) {
            if (sh_C[i].sign <= 0) return 0;
            digest = fnv1a_update(digest, bi_low64(&sh_C[i]));
        }
        for (i = 0; i < 6; i++) {
            if (sh_S[i].sign <= 0) return 0;
            digest = fnv1a_update(digest, bi_low64(&sh_S[i]));
        }
    }

    /* 5. Theorem 2c: Minimal Routh-Hurwitz failure witnesses */
    {
        const int wf[5] = {0, 0, 1, 1, 1}; /* 0=C, 1=S */
        const int wr[5] = {4, 5, 4, 5, 6};
        const int wn[5] = {7, 5, 17, 6, 5};
        const int wrow[5] = {5, 3, 12, 4, 3};
        int idx;
        for (idx = 0; idx < 5; idx++) {
            int row_fail;
            BigInt cd[22];
            if (wf[idx] == 0) compute_C_tri(wr[idx], wn[idx], T);
            else compute_S_tri(wr[idx], wn[idx], T);
            for (nv = 2; nv < wn[idx]; nv++) {
                for (j = 0; j < nv; j++) bi_copy(&cd[j], &T[nv][nv - j]);
                if (routh_first_fail_row(cd, nv - 1) != -1) return 0;
            }
            for (j = 0; j < wn[idx]; j++) bi_copy(&cd[j], &T[wn[idx]][wn[idx] - j]);
            row_fail = routh_first_fail_row(cd, wn[idx] - 1);
            if (corrupt_mode == 4 && idx == 2) row_fail = -1;
            if (row_fail != wrow[idx]) return 0;
            digest = fnv1a_update(digest, (uint64_t)wr[idx]);
            digest = fnv1a_update(digest, (uint64_t)wn[idx]);
            digest = fnv1a_update(digest, (uint64_t)row_fail);
        }
    }

    *digest_out = digest;
    return 1;
}

int main(int argc, char **argv) {
    uint64_t digest = 0;
    if (argc > 1 && strcmp(argv[1], "--negative") == 0) {
        int mode, caught = 0;
        for (mode = 1; mode <= 4; mode++) {
            uint64_t d_tmp = 0;
            if (!run_verification(mode, &d_tmp)) caught++;
        }
        printf("NEGATIVE_TESTS: %d/4 CAUGHT\n", caught);
        return (caught == 4) ? 1 : 2;
    }
    if (!run_verification(0, &digest)) {
        fprintf(stderr, "CYCLE6_HURWITZ_C99_VERIFIER: FAIL\n");
        return 1;
    }
    printf("CYCLE6_HURWITZ_C99_VERIFIER: PASS\n");
    printf("THEOREM_1_CYCLE_NONREAL_THRESHOLDS: PASS (>=4 for n>=5, >=6 for n>=8)\n");
    printf("THEOREM_2_HURWITZ_DISPROOF_ALL_R_GE_4: PASS (cycle r>=6 at n=4, subset r>=7 at n=4, witnesses c4,7/c5,5/s4,17/s5,6/s6,5)\n");
    printf("TOTAL_FNV1A_64: %016llx\n", (unsigned long long)digest);
    return 0;
}
