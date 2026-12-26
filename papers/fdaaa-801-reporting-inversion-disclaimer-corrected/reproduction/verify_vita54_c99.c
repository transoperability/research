/*
 * Float-Free ISO C99 Independent Verifier for VITA-54 (EMPIRICA)
 * Parses frozen vita54_ct_census_19734.tsv (19,734 trials) and checks
 * every exact integer count and cross-multiplied inequality.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int rate_gt(long long a, long long b, long long c, long long d) {
    return (a * d) > (c * b);
}

int main(void) {
    FILE *fp = fopen("vita54_ct_census_19734.tsv", "r");
    char buf[1024];
    int fails = 0;

    if (!fp) {
        fprintf(stderr, "ERROR: cannot open TSV\n");
        return 1;
    }
    if (!fgets(buf, sizeof(buf), fp)) {
        fclose(fp);
        return 1;
    }

    int n_rows = 0;
    int pos_462 = 0, pos_276 = 0, pos_493 = 0, pos_235 = 0, pos_578 = 0;

    int n_p[4] = {0}, comp_p[4] = {0}, term_p[4] = {0};
    int us_res_p[4] = {0}, us_n_p[4] = {0}, nus_res_p[4] = {0}, nus_n_p[4] = {0};
    int why_p[4] = {0}, acc_p[4] = {0}, eff_p[4] = {0}, sn_p[4] = {0}, sc_p[4] = {0}, bus_p[4] = {0};

    int us24_ind_res = 0, us24_ind_n = 0, nu24_ind_res = 0, nu24_ind_n = 0;
    int us24_oth_res = 0, us24_oth_n = 0, nu24_oth_res = 0, nu24_oth_n = 0;
    int us24_nih_res = 0, us24_nih_n = 0, nu24_nih_res = 0, nu24_nih_n = 0;

    int why_ind = 0, acc_ind = 0, eff_ind = 0, bus_ind = 0;
    int why_oth = 0, acc_oth = 0, eff_oth = 0;
    int why_nih = 0, acc_nih = 0;

    int saf_naive_all = 0, saf_clean_all = 0;

    int n_onc = 0, term_onc = 0, n_other = 0, term_other = 0;
    int n_rand = 0, term_rand = 0, n_nonrand = 0, term_nonrand = 0;
    int n_child = 0, term_child = 0, res_child = 0, comp_child = 0;
    int n_adult = 0, term_adult = 0, res_adult = 0, comp_adult = 0;
    int res_bio = 0, comp_bio = 0, res_drug = 0, comp_drug = 0;

    while (fgets(buf, sizeof(buf), fp)) {
        char *toks[18];
        int idx = 0;
        char *p = buf;
        size_t len = strlen(buf);
        while (len > 0 && (buf[len - 1] == '\n' || buf[len - 1] == '\r')) buf[--len] = '\0';
        toks[idx++] = p;
        while (*p && idx < 18) {
            if (*p == '\t') { *p = '\0'; toks[idx++] = p + 1; }
            p++;
        }
        if (idx != 18) { fails++; continue; }
        n_rows++;

        const char *nct = toks[0];
        const char *phase = toks[1];
        const char *status = toks[2];
        const char *sp = toks[3];
        int has_res = atoi(toks[4]);
        int has_us = atoi(toks[5]);
        int is_cov = atoi(toks[6]);
        int is_onc = atoi(toks[7]);
        int is_child = atoi(toks[8]);
        int is_bio = atoi(toks[9]);
        int is_rand = atoi(toks[10]);
        int enroll = atoi(toks[11]);
        int w_ne = atoi(toks[12]);
        int w_acc = atoi(toks[13]);
        int w_eff = atoi(toks[14]);
        int w_sn = atoi(toks[15]);
        int w_sc = atoi(toks[16]);
        int w_bus = atoi(toks[17]);

        int is_comp = (strcmp(status, "COMPLETED") == 0);
        int is_term = (strcmp(status, "TERMINATED") == 0 || strcmp(status, "WITHDRAWN") == 0);

        if (strcmp(nct, "NCT04625972") == 0 && strcmp(phase, "P3") == 0 && is_comp && has_res == 1 && enroll == 1131) pos_462 = 1;
        if (strcmp(nct, "NCT02763475") == 0 && strcmp(phase, "P2") == 0 && is_comp && has_res == 0 && has_us == 0 && is_onc == 1) pos_276 = 1;
        if (strcmp(nct, "NCT04931667") == 0 && strcmp(phase, "P3") == 0 && is_term && w_sn == 1 && w_sc == 0) pos_493 = 1;
        if (strcmp(nct, "NCT02352753") == 0 && strcmp(phase, "P3") == 0 && is_term && w_sn == 1 && w_sc == 1) pos_235 = 1;
        if (strcmp(nct, "NCT05780463") == 0 && strcmp(phase, "P3") == 0 && is_comp && strcmp(sp, "NIH") == 0 && has_res == 1) pos_578 = 1;

        saf_naive_all += w_sn;
        saf_clean_all += w_sc;

        int pi = -1;
        if (strcmp(phase, "P1") == 0) pi = 0;
        else if (strcmp(phase, "P2") == 0) pi = 1;
        else if (strcmp(phase, "P3") == 0) pi = 2;
        else if (strcmp(phase, "P4") == 0) pi = 3;

        if (pi >= 0) {
            n_p[pi]++;
            if (is_comp) {
                comp_p[pi]++;
                if (has_us) { us_n_p[pi]++; us_res_p[pi] += has_res; }
                else { nus_n_p[pi]++; nus_res_p[pi] += has_res; }
            }
            if (is_term) {
                term_p[pi]++;
                if (w_ne) {
                    why_p[pi]++;
                    acc_p[pi] += w_acc;
                    eff_p[pi] += w_eff;
                    sn_p[pi] += w_sn;
                    sc_p[pi] += w_sc;
                    bus_p[pi] += w_bus;
                }
            }
        }

        if (is_comp && pi >= 1) {
            if (strcmp(sp, "INDUSTRY") == 0) {
                if (has_us) { us24_ind_n++; us24_ind_res += has_res; }
                else { nu24_ind_n++; nu24_ind_res += has_res; }
            } else if (strcmp(sp, "OTHER") == 0) {
                if (has_us) { us24_oth_n++; us24_oth_res += has_res; }
                else { nu24_oth_n++; nu24_oth_res += has_res; }
            } else if (strcmp(sp, "NIH") == 0) {
                if (has_us) { us24_nih_n++; us24_nih_res += has_res; }
                else { nu24_nih_n++; nu24_nih_res += has_res; }
            }
        }

        if (is_term && w_ne) {
            if (strcmp(sp, "INDUSTRY") == 0) {
                why_ind++; acc_ind += w_acc; eff_ind += w_eff; bus_ind += w_bus;
            } else if (strcmp(sp, "OTHER") == 0) {
                why_oth++; acc_oth += w_acc; eff_oth += w_eff;
            } else if (strcmp(sp, "NIH") == 0) {
                why_nih++; acc_nih += w_acc;
            }
        }

        if (is_cov == 0 && (pi == 1 || pi == 2)) {
            if (is_onc) { n_onc++; term_onc += is_term; }
            else { n_other++; term_other += is_term; }

            if (is_rand) { n_rand++; term_rand += is_term; }
            else { n_nonrand++; term_nonrand += is_term; }

            if (is_child) {
                n_child++; term_child += is_term;
                if (is_comp) { comp_child++; res_child += has_res; }
            } else {
                n_adult++; term_adult += is_term;
                if (is_comp) { comp_adult++; res_adult += has_res; }
            }

            if (is_bio && is_comp) { comp_bio++; res_bio += has_res; }
            if (!is_bio && is_comp) { comp_drug++; res_drug += has_res; }
        }
    }
    fclose(fp);

    if (n_rows != 19734) fails++;
    if (!(pos_462 && pos_276 && pos_493 && pos_235 && pos_578)) fails++;

    if (!rate_gt(us_res_p[1], us_n_p[1], 3LL * us_res_p[0], us_n_p[0])) fails++;
    if (!rate_gt(us_res_p[1], us_n_p[1], 4LL * nus_res_p[1], nus_n_p[1])) fails++;
    if (!rate_gt(us_res_p[2], us_n_p[2], 4LL * nus_res_p[2], nus_n_p[2])) fails++;
    if (!rate_gt(us_res_p[3], us_n_p[3], 8LL * nus_res_p[3], nus_n_p[3])) fails++;
    if (!rate_gt(us24_oth_res, us24_oth_n, 10LL * nu24_oth_res, nu24_oth_n)) fails++;
    if (!rate_gt(nu24_ind_res, nu24_ind_n, 4LL * nu24_oth_res, nu24_oth_n)) fails++;
    if (!rate_gt(us24_nih_res, us24_nih_n, us24_ind_res, us24_ind_n)) fails++;

    if (!rate_gt(term_p[1], n_p[1], term_p[0], n_p[0])) fails++;
    if (!rate_gt(term_p[1], n_p[1], term_p[2], n_p[2])) fails++;
    if (!rate_gt(term_p[1], n_p[1], term_p[3], n_p[3])) fails++;
    if (!(2 * saf_clean_all < saf_naive_all)) fails++;
    if (!(2 * sc_p[2] < sn_p[2])) fails++;
    if (!rate_gt(100LL * eff_p[2], why_p[2], 399LL * eff_p[0], why_p[0])) fails++;
    if (!rate_gt(bus_p[0], why_p[0], bus_p[2], why_p[2])) fails++;
    if (!rate_gt(acc_oth, why_oth, 2LL * acc_ind, why_ind)) fails++;
    if (!rate_gt(acc_nih, why_nih, 2LL * acc_ind, why_ind)) fails++;
    if (!rate_gt(eff_ind, why_ind, 2LL * eff_oth, why_oth)) fails++;

    if (!rate_gt(term_onc, n_onc, term_other, n_other)) fails++;
    if (!rate_gt(term_nonrand, n_nonrand, term_rand, n_rand)) fails++;
    if (!rate_gt(term_adult, n_adult, term_child, n_child)) fails++;
    if (!rate_gt(res_child, comp_child, res_adult, comp_adult)) fails++;
    if (!rate_gt(res_bio, comp_bio, res_drug, comp_drug)) fails++;

    printf("C_VITA54 ROWS=%d POSITIVE_CHECKS=%d\n", n_rows, pos_462 + pos_276 + pos_493 + pos_235 + pos_578);
    printf("C_PHASE P1=(%d,t=%d,us=%d/%d) P2=(%d,t=%d,us=%d/%d,nu=%d/%d) P3=(%d,t=%d,us=%d/%d,nu=%d/%d) P4=(%d,t=%d,us=%d/%d,nu=%d/%d)\n",
           n_p[0], term_p[0], us_res_p[0], us_n_p[0],
           n_p[1], term_p[1], us_res_p[1], us_n_p[1], nus_res_p[1], nus_n_p[1],
           n_p[2], term_p[2], us_res_p[2], us_n_p[2], nus_res_p[2], nus_n_p[2],
           n_p[3], term_p[3], us_res_p[3], us_n_p[3], nus_res_p[3], nus_n_p[3]);
    printf("C_FDAAA_SP IND=(us=%d/%d,nu=%d/%d) OTH=(us=%d/%d,nu=%d/%d) NIH=(us=%d/%d,nu=%d/%d)\n",
           us24_ind_res, us24_ind_n, nu24_ind_res, nu24_ind_n,
           us24_oth_res, us24_oth_n, nu24_oth_res, nu24_oth_n,
           us24_nih_res, us24_nih_n, nu24_nih_res, nu24_nih_n);
    printf("C_WHY SAF=(naive=%d,clean=%d) P1=(eff=%d/%d,bus=%d) P3=(eff=%d/%d,sn=%d,sc=%d) IND=(%d,acc=%d,eff=%d,bus=%d) OTH=(%d,acc=%d,eff=%d) NIH=(%d,acc=%d)\n",
           saf_naive_all, saf_clean_all, eff_p[0], why_p[0], bus_p[0], eff_p[2], why_p[2], sn_p[2], sc_p[2],
           why_ind, acc_ind, eff_ind, bus_ind, why_oth, acc_oth, eff_oth, why_nih, acc_nih);
    printf("C_NC23 ONC=(%d/%d) OTH=(%d/%d) RAND=(%d/%d) NONR=(%d/%d) CHILD=(%d/%d,res=%d/%d) ADULT=(%d/%d,res=%d/%d) BIO=(%d/%d) DRUG=(%d/%d)\n",
           term_onc, n_onc, term_other, n_other, term_rand, n_rand, term_nonrand, n_nonrand,
           term_child, n_child, res_child, comp_child, term_adult, n_adult, res_adult, comp_adult,
           res_bio, comp_bio, res_drug, comp_drug);
    printf("C_VERIFY_STATUS=%s fails=%d\n", fails == 0 ? "PASS" : "FAIL", fails);
    return fails == 0 ? 0 : 1;
}
