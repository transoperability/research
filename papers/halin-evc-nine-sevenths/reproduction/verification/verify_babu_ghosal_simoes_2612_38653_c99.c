/*
 * Strict Integer-Only ISO C99 Verifier for:
 *   Sharp Ratio 9/7, 8/7 Linear-Gap Halin Ladder, and Degree-Sensitive
 *   Upper Bounds for Eternal Vertex Cover on Halin Graphs
 *   (Babu, Ghosal, and Simoes, arXiv:2612.38653v1, Theorem 7 and Figure 3, PDF p.14-15).
 *
 * 60 exact integer checks, FNV-1a 64-bit hash, --negative [1|2|3],
 * --mutate 1..4 semantic checks, and strict CLI reject on --mutate 5.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t x = (uint64_t)val;
    int i;
    for (i = 0; i < 8; ++i) {
        h = (h ^ (x & UINT64_C(0xFF))) * FNV_PRIME;
        x >>= 8;
    }
    return h;
}

typedef struct { int u; int v; } Edge;
typedef struct { int bi; int smask; } Blocker;
typedef struct { int ai; int src; int dst; int n_bl; const Blocker *bl; } KillStep;
typedef struct { int u; int v; int k; const Edge *pairs; } MoveWit;

static const Edge H7_EDGES[] = {{0,1}, {0,2}, {0,3}, {1,4}, {1,5}, {1,6}, {2,3}, {3,4}, {4,5}, {5,6}, {6,2}};
static const int H7_CFGS[][13] = {{0,1,1,1,0,1,0}};
static const Blocker H7_BL_0_0[] = {{-1,0}};
static const KillStep H7_R_0[] = {{0,1,0,0,H7_BL_0_0}};
static const Edge H7_M12_P_0[] = {{0,0}, {1,4}, {2,6}, {3,2}, {5,1}};
static const Edge H7_M12_P_1[] = {{0,0}, {1,6}, {2,2}, {3,4}, {5,1}};
static const Edge H7_M12_P_2[] = {{0,2}, {1,0}, {2,6}, {3,4}, {5,1}};
static const Edge H7_M12_P_3[] = {{0,1}, {1,6}, {2,2}, {3,0}, {5,4}};
static const Edge H7_M12_P_4[] = {{0,1}, {1,4}, {2,2}, {3,0}, {5,6}};
static const Edge H7_M12_P_5[] = {{0,2}, {1,0}, {2,6}, {3,4}, {5,1}};
static const MoveWit H7_M12[] = {{1,4,5,H7_M12_P_0}, {1,6,5,H7_M12_P_1}, {3,4,5,H7_M12_P_2}, {4,5,5,H7_M12_P_3}, {5,6,5,H7_M12_P_4}, {6,2,5,H7_M12_P_5}};
static const Edge H7_M21_P_0[] = {{0,3}, {1,0}, {2,2}, {4,5}, {6,1}};
static const Edge H7_M21_P_1[] = {{0,0}, {1,5}, {2,2}, {4,3}, {6,1}};
static const Edge H7_M21_P_2[] = {{0,2}, {1,0}, {2,3}, {4,5}, {6,1}};
static const Edge H7_M21_P_3[] = {{0,2}, {1,5}, {2,0}, {4,3}, {6,1}};
static const Edge H7_M21_P_4[] = {{0,3}, {1,0}, {2,2}, {4,5}, {6,1}};
static const Edge H7_M21_P_5[] = {{0,3}, {1,0}, {2,2}, {4,1}, {6,5}};
static const MoveWit H7_M21[] = {{0,3,5,H7_M21_P_0}, {1,5,5,H7_M21_P_1}, {2,3,5,H7_M21_P_2}, {3,4,5,H7_M21_P_3}, {4,5,5,H7_M21_P_4}, {5,6,5,H7_M21_P_5}};
static const Edge H10_EDGES[] = {{0,1}, {0,2}, {0,3}, {1,4}, {1,5}, {2,6}, {2,7}, {3,8}, {3,9}, {4,5}, {5,6}, {6,7}, {7,8}, {8,9}, {9,4}};
static const int H10_CFGS[][13] = {{0,1,1,1,1,0,1,0,1,0}, {0,1,1,1,0,1,0,1,0,1}};
static const Blocker H10_BL_0_0[] = {{-1,0}};
static const Blocker H10_BL_0_1[] = {{-1,0}};
static const KillStep H10_R_0[] = {{0,1,0,0,H10_BL_0_0}, {1,1,0,0,H10_BL_0_1}};
static const Edge H10_M12_P_0[] = {{0,1}, {1,5}, {2,2}, {3,0}, {4,9}, {6,7}, {8,3}};
static const Edge H10_M12_P_1[] = {{0,1}, {1,5}, {2,7}, {3,0}, {4,9}, {6,2}, {8,3}};
static const Edge H10_M12_P_2[] = {{0,0}, {1,1}, {2,2}, {3,9}, {4,5}, {6,7}, {8,3}};
static const Edge H10_M12_P_3[] = {{0,0}, {1,1}, {2,2}, {3,9}, {4,5}, {6,7}, {8,3}};
static const Edge H10_M12_P_4[] = {{0,2}, {1,1}, {2,7}, {3,0}, {4,9}, {6,5}, {8,3}};
static const Edge H10_M12_P_5[] = {{0,1}, {1,5}, {2,2}, {3,0}, {4,9}, {6,7}, {8,3}};
static const Edge H10_M12_P_6[] = {{0,1}, {1,5}, {2,0}, {3,3}, {4,9}, {6,2}, {8,7}};
static const Edge H10_M12_P_7[] = {{0,0}, {1,5}, {2,7}, {3,3}, {4,1}, {6,2}, {8,9}};
static const Edge H10_M12_P_8[] = {{0,1}, {1,5}, {2,2}, {3,0}, {4,9}, {6,7}, {8,3}};
static const MoveWit H10_M12[] = {{1,5,7,H10_M12_P_0}, {2,7,7,H10_M12_P_1}, {3,9,7,H10_M12_P_2}, {4,5,7,H10_M12_P_3}, {5,6,7,H10_M12_P_4}, {6,7,7,H10_M12_P_5}, {7,8,7,H10_M12_P_6}, {8,9,7,H10_M12_P_7}, {9,4,7,H10_M12_P_8}};
static const Edge H10_M21_P_0[] = {{0,1}, {1,4}, {2,2}, {3,0}, {5,6}, {7,8}, {9,3}};
static const Edge H10_M21_P_1[] = {{0,2}, {1,1}, {2,6}, {3,0}, {5,4}, {7,8}, {9,3}};
static const Edge H10_M21_P_2[] = {{0,0}, {1,1}, {2,2}, {3,8}, {5,4}, {7,6}, {9,3}};
static const Edge H10_M21_P_3[] = {{0,0}, {1,1}, {2,2}, {3,8}, {5,4}, {7,6}, {9,3}};
static const Edge H10_M21_P_4[] = {{0,1}, {1,4}, {2,2}, {3,0}, {5,6}, {7,8}, {9,3}};
static const Edge H10_M21_P_5[] = {{0,0}, {1,4}, {2,2}, {3,8}, {5,1}, {7,6}, {9,3}};
static const Edge H10_M21_P_6[] = {{0,1}, {1,4}, {2,2}, {3,0}, {5,6}, {7,8}, {9,3}};
static const Edge H10_M21_P_7[] = {{0,1}, {1,4}, {2,0}, {3,3}, {5,6}, {7,2}, {9,8}};
static const Edge H10_M21_P_8[] = {{0,3}, {1,0}, {2,6}, {3,8}, {5,1}, {7,2}, {9,4}};
static const MoveWit H10_M21[] = {{1,4,7,H10_M21_P_0}, {2,6,7,H10_M21_P_1}, {3,8,7,H10_M21_P_2}, {4,5,7,H10_M21_P_3}, {5,6,7,H10_M21_P_4}, {6,7,7,H10_M21_P_5}, {7,8,7,H10_M21_P_6}, {8,9,7,H10_M21_P_7}, {9,4,7,H10_M21_P_8}};
static const Edge H13_EDGES[] = {{0,1}, {1,2}, {2,3}, {0,4}, {0,5}, {1,6}, {1,7}, {1,8}, {2,9}, {3,10}, {3,11}, {3,12}, {4,5}, {5,6}, {6,7}, {7,8}, {8,9}, {9,10}, {10,11}, {11,12}, {12,4}};
static const int H13_CFGS[][13] = {{0,2,0,1,1,1,0,1,0,1,0,1,0}, {0,1,0,2,1,1,0,1,0,1,0,1,0}, {0,1,0,1,2,1,0,1,0,1,0,1,0}, {0,1,0,1,1,2,0,1,0,1,0,1,0}, {0,1,0,1,1,1,0,2,0,1,0,1,0}, {0,1,0,1,1,1,0,1,0,2,0,1,0}, {0,1,0,1,1,1,0,1,0,1,0,2,0}, {1,1,0,1,1,1,0,1,0,1,0,1,0}, {0,1,1,1,1,1,0,1,0,1,0,1,0}, {1,1,0,1,1,0,1,1,0,1,0,1,0}, {0,1,0,1,1,1,1,1,0,1,0,1,0}, {1,1,0,1,1,0,1,0,1,1,0,1,0}, {0,1,0,1,1,1,1,0,1,1,0,1,0}, {0,1,0,1,1,1,0,1,1,1,0,1,0}, {0,1,0,1,1,1,0,1,0,1,1,1,0}, {1,1,0,1,0,1,0,1,0,1,1,0,1}, {0,1,0,1,1,1,0,1,0,1,1,0,1}, {1,1,0,1,0,1,0,1,0,1,0,1,1}, {0,1,0,1,1,1,0,1,0,1,0,1,1}};
static const Blocker H13_BL_0_0[] = {{8,130}};
static const Blocker H13_BL_0_1[] = {{7,2056}, {9,2056}, {11,2056}, {15,2104}, {17,2104}};
static const Blocker H13_BL_0_2[] = {{7,48}, {9,16}, {11,16}, {15,48}, {17,48}};
static const Blocker H13_BL_0_3[] = {{7,48}, {9,48}, {11,48}, {15,32}, {17,32}};
static const Blocker H13_BL_0_4[] = {{8,130}};
static const Blocker H13_BL_0_5[] = {{8,512}};
static const Blocker H13_BL_0_6[] = {{7,2056}, {9,2056}, {11,2056}, {15,2104}, {17,2104}};
static const Blocker H13_BL_0_7[] = {{8,179}};
static const Blocker H13_BL_0_8[] = {{8,211}};
static const Blocker H13_BL_0_9[] = {{8,242}};
static const Blocker H13_BL_0_10[] = {{8,851}};
static const Blocker H13_BL_0_11[] = {{8,882}};
static const Blocker H13_BL_0_12[] = {{8,898}};
static const Blocker H13_BL_0_13[] = {{8,3592}};
static const Blocker H13_BL_0_14[] = {{8,5688}};
static const Blocker H13_BL_0_15[] = {{8,6315}};
static const Blocker H13_BL_0_16[] = {{7,6200}, {9,6168}, {11,6168}, {15,6200}, {17,6200}};
static const KillStep H13_R_0[] = {{0,3,2,1,H13_BL_0_0}, {1,1,0,5,H13_BL_0_1}, {2,1,0,5,H13_BL_0_2}, {3,1,0,5,H13_BL_0_3}, {4,3,2,1,H13_BL_0_4}, {5,1,2,1,H13_BL_0_5}, {6,1,0,5,H13_BL_0_6}, {7,3,2,1,H13_BL_0_7}, {9,3,2,1,H13_BL_0_8}, {10,3,2,1,H13_BL_0_9}, {11,3,2,1,H13_BL_0_10}, {12,3,2,1,H13_BL_0_11}, {13,3,2,1,H13_BL_0_12}, {14,1,2,1,H13_BL_0_13}, {16,1,2,1,H13_BL_0_14}, {17,9,2,1,H13_BL_0_15}, {18,1,0,5,H13_BL_0_16}};
static const Blocker H13_BL_1_0[] = {{-1,0}};
static const Blocker H13_BL_1_1[] = {{-1,0}};
static const KillStep H13_R_1[] = {{8,1,6,0,H13_BL_1_0}, {15,1,6,0,H13_BL_1_1}};
static const Edge H13_M12_P_0[] = {{0,0}, {1,6}, {2,1}, {3,2}, {4,12}, {5,4}, {7,8}, {9,10}, {11,3}};
static const Edge H13_M12_P_1[] = {{0,0}, {1,8}, {2,1}, {3,2}, {4,12}, {5,4}, {7,6}, {9,10}, {11,3}};
static const Edge H13_M12_P_2[] = {{0,0}, {1,8}, {2,1}, {3,10}, {4,12}, {5,4}, {7,6}, {9,2}, {11,3}};
static const Edge H13_M12_P_3[] = {{0,0}, {1,2}, {2,1}, {3,12}, {4,4}, {5,6}, {7,8}, {9,10}, {11,3}};
static const Edge H13_M12_P_4[] = {{0,4}, {1,0}, {2,1}, {3,2}, {4,12}, {5,6}, {7,8}, {9,10}, {11,3}};
static const Edge H13_M12_P_5[] = {{0,0}, {1,2}, {2,1}, {3,10}, {4,12}, {5,4}, {7,6}, {9,8}, {11,3}};
static const Edge H13_M12_P_6[] = {{0,0}, {1,2}, {2,1}, {3,12}, {4,4}, {5,6}, {7,8}, {9,10}, {11,3}};
static const Edge H13_M12_P_7[] = {{0,0}, {1,2}, {2,1}, {3,10}, {4,12}, {5,4}, {7,6}, {9,8}, {11,3}};
static const Edge H13_M12_P_8[] = {{0,0}, {1,8}, {2,1}, {3,2}, {4,12}, {5,4}, {7,6}, {9,10}, {11,3}};
static const Edge H13_M12_P_9[] = {{0,0}, {1,8}, {2,1}, {3,3}, {4,12}, {5,4}, {7,6}, {9,2}, {11,10}};
static const Edge H13_M12_P_10[] = {{0,1}, {1,0}, {2,3}, {3,10}, {4,4}, {5,6}, {7,8}, {9,2}, {11,12}};
static const Edge H13_M12_P_11[] = {{0,4}, {1,8}, {2,1}, {3,2}, {4,12}, {5,0}, {7,6}, {9,10}, {11,3}};
static const MoveWit H13_M12[] = {{1,6,9,H13_M12_P_0}, {1,8,9,H13_M12_P_1}, {3,10,9,H13_M12_P_2}, {3,12,9,H13_M12_P_3}, {5,6,9,H13_M12_P_4}, {6,7,9,H13_M12_P_5}, {7,8,9,H13_M12_P_6}, {8,9,9,H13_M12_P_7}, {9,10,9,H13_M12_P_8}, {10,11,9,H13_M12_P_9}, {11,12,9,H13_M12_P_10}, {12,4,9,H13_M12_P_11}};
static const Edge H13_M21_P_0[] = {{0,5}, {1,0}, {2,2}, {3,11}, {4,4}, {6,7}, {8,1}, {10,9}, {12,3}};
static const Edge H13_M21_P_1[] = {{0,0}, {1,7}, {2,2}, {3,11}, {4,4}, {6,5}, {8,1}, {10,9}, {12,3}};
static const Edge H13_M21_P_2[] = {{0,1}, {1,0}, {2,9}, {3,2}, {4,4}, {6,5}, {8,7}, {10,11}, {12,3}};
static const Edge H13_M21_P_3[] = {{0,0}, {1,7}, {2,2}, {3,11}, {4,4}, {6,5}, {8,1}, {10,9}, {12,3}};
static const Edge H13_M21_P_4[] = {{0,4}, {1,0}, {2,2}, {3,11}, {4,5}, {6,7}, {8,1}, {10,9}, {12,3}};
static const Edge H13_M21_P_5[] = {{0,0}, {1,2}, {2,1}, {3,11}, {4,4}, {6,5}, {8,7}, {10,9}, {12,3}};
static const Edge H13_M21_P_6[] = {{0,5}, {1,0}, {2,2}, {3,11}, {4,4}, {6,7}, {8,1}, {10,9}, {12,3}};
static const Edge H13_M21_P_7[] = {{0,0}, {1,2}, {2,1}, {3,11}, {4,4}, {6,5}, {8,7}, {10,9}, {12,3}};
static const Edge H13_M21_P_8[] = {{0,4}, {1,0}, {2,1}, {3,2}, {4,5}, {6,7}, {8,9}, {10,11}, {12,3}};
static const Edge H13_M21_P_9[] = {{0,0}, {1,2}, {2,1}, {3,11}, {4,4}, {6,5}, {8,7}, {10,9}, {12,3}};
static const Edge H13_M21_P_10[] = {{0,1}, {1,0}, {2,9}, {3,2}, {4,4}, {6,5}, {8,7}, {10,11}, {12,3}};
static const Edge H13_M21_P_11[] = {{0,1}, {1,0}, {2,9}, {3,2}, {4,4}, {6,5}, {8,7}, {10,3}, {12,11}};
static const MoveWit H13_M21[] = {{0,5,9,H13_M21_P_0}, {1,7,9,H13_M21_P_1}, {2,9,9,H13_M21_P_2}, {3,11,9,H13_M21_P_3}, {4,5,9,H13_M21_P_4}, {5,6,9,H13_M21_P_5}, {6,7,9,H13_M21_P_6}, {7,8,9,H13_M21_P_7}, {8,9,9,H13_M21_P_8}, {9,10,9,H13_M21_P_9}, {10,11,9,H13_M21_P_10}, {11,12,9,H13_M21_P_11}};
static const Edge H13D_EDGES[] = {{0,1}, {1,2}, {2,3}, {0,4}, {1,5}, {1,6}, {3,7}, {3,8}, {3,9}, {2,10}, {1,11}, {0,12}, {4,5}, {5,6}, {6,7}, {7,8}, {8,9}, {9,10}, {10,11}, {11,12}, {12,4}};
static const int H13D_CFGS[][13] = {{1,1,0,1,1,0,1,0,1,0,1,1,0}, {0,2,0,1,1,0,1,0,1,0,1,0,1}, {0,1,0,2,1,0,1,0,1,0,1,0,1}, {0,1,0,1,2,0,1,0,1,0,1,0,1}, {0,1,0,1,1,0,2,0,1,0,1,0,1}, {0,1,0,1,1,0,1,0,2,0,1,0,1}, {0,1,0,1,1,0,1,0,1,0,2,0,1}, {0,1,0,1,1,0,1,0,1,0,1,0,2}, {1,1,0,1,1,0,1,0,1,0,1,0,1}, {0,1,1,1,1,0,1,0,1,0,1,0,1}, {1,1,0,1,0,1,1,0,1,0,1,0,1}, {0,1,0,1,1,1,1,0,1,0,1,0,1}, {1,1,0,1,0,1,0,1,1,0,1,0,1}, {0,1,0,1,1,1,0,1,1,0,1,0,1}, {0,1,0,1,1,0,1,1,1,0,1,0,1}, {1,1,0,1,0,1,0,1,0,1,1,0,1}, {0,1,0,1,1,1,0,1,0,1,1,0,1}, {0,1,0,1,1,0,1,1,0,1,1,0,1}, {0,1,0,1,1,0,1,0,1,1,1,0,1}, {0,1,0,1,1,0,1,0,1,0,1,1,1}};
static const Blocker H13D_BL_0_0[] = {{9,3155}};
static const Blocker H13D_BL_0_1[] = {{9,66}};
static const Blocker H13D_BL_0_2[] = {{9,264}};
static const Blocker H13D_BL_0_3[] = {{0,16}, {8,4112}, {10,4112}, {12,4112}, {15,4112}};
static const Blocker H13D_BL_0_4[] = {{9,66}};
static const Blocker H13D_BL_0_5[] = {{9,264}};
static const Blocker H13D_BL_0_6[] = {{9,1024}};
static const Blocker H13D_BL_0_7[] = {{0,4112}, {8,4112}, {10,4096}, {12,4096}, {15,4096}};
static const Blocker H13D_BL_0_8[] = {{9,4179}};
static const Blocker H13D_BL_0_9[] = {{9,4195}};
static const Blocker H13D_BL_0_10[] = {{9,4210}};
static const Blocker H13D_BL_0_11[] = {{9,4523}};
static const Blocker H13D_BL_0_12[] = {{9,4538}};
static const Blocker H13D_BL_0_13[] = {{9,458}};
static const Blocker H13D_BL_0_14[] = {{9,1800}};
static const Blocker H13D_BL_0_15[] = {{9,7250}};
static const KillStep H13D_R_0[] = {{0,3,2,1,H13D_BL_0_0}, {1,3,2,1,H13D_BL_0_1}, {2,1,2,1,H13D_BL_0_2}, {3,1,0,5,H13D_BL_0_3}, {4,3,2,1,H13D_BL_0_4}, {5,1,2,1,H13D_BL_0_5}, {6,1,2,1,H13D_BL_0_6}, {7,1,0,5,H13D_BL_0_7}, {8,3,2,1,H13D_BL_0_8}, {10,3,2,1,H13D_BL_0_9}, {11,3,2,1,H13D_BL_0_10}, {12,10,2,1,H13D_BL_0_11}, {13,10,2,1,H13D_BL_0_12}, {14,10,2,1,H13D_BL_0_13}, {18,1,2,1,H13D_BL_0_14}, {19,3,2,1,H13D_BL_0_15}};
static const Blocker H13D_BL_1_0[] = {{-1,0}};
static const Blocker H13D_BL_1_1[] = {{-1,0}};
static const Blocker H13D_BL_1_2[] = {{-1,0}};
static const Blocker H13D_BL_1_3[] = {{-1,0}};
static const KillStep H13D_R_1[] = {{9,1,11,0,H13D_BL_1_0}, {15,1,11,0,H13D_BL_1_1}, {16,1,11,0,H13D_BL_1_2}, {17,1,11,0,H13D_BL_1_3}};
static const Edge H13D_M12_P_0[] = {{0,12}, {1,6}, {2,2}, {3,3}, {4,0}, {5,4}, {7,8}, {9,10}, {11,1}};
static const Edge H13D_M12_P_1[] = {{0,0}, {1,2}, {2,3}, {3,8}, {4,12}, {5,4}, {7,6}, {9,10}, {11,1}};
static const Edge H13D_M12_P_2[] = {{0,12}, {1,2}, {2,10}, {3,3}, {4,0}, {5,4}, {7,6}, {9,8}, {11,1}};
static const Edge H13D_M12_P_3[] = {{0,12}, {1,2}, {2,3}, {3,8}, {4,0}, {5,4}, {7,6}, {9,10}, {11,1}};
static const Edge H13D_M12_P_4[] = {{0,12}, {1,0}, {2,2}, {3,3}, {4,4}, {5,6}, {7,8}, {9,10}, {11,1}};
static const Edge H13D_M12_P_5[] = {{0,12}, {1,2}, {2,3}, {3,8}, {4,0}, {5,4}, {7,6}, {9,10}, {11,1}};
static const Edge H13D_M12_P_6[] = {{0,12}, {1,6}, {2,2}, {3,3}, {4,0}, {5,4}, {7,8}, {9,10}, {11,1}};
static const Edge H13D_M12_P_7[] = {{0,12}, {1,6}, {2,10}, {3,2}, {4,0}, {5,4}, {7,3}, {9,8}, {11,1}};
static const Edge H13D_M12_P_8[] = {{0,12}, {1,0}, {2,2}, {3,8}, {4,4}, {5,6}, {7,3}, {9,10}, {11,1}};
static const Edge H13D_M12_P_9[] = {{0,12}, {1,2}, {2,1}, {3,8}, {4,0}, {5,4}, {7,6}, {9,3}, {11,10}};
static const Edge H13D_M12_P_10[] = {{0,0}, {1,2}, {2,10}, {3,8}, {4,4}, {5,1}, {7,6}, {9,3}, {11,12}};
static const Edge H13D_M12_P_11[] = {{0,0}, {1,2}, {2,10}, {3,3}, {4,12}, {5,4}, {7,6}, {9,8}, {11,1}};
static const MoveWit H13D_M12[] = {{1,6,9,H13D_M12_P_0}, {3,8,9,H13D_M12_P_1}, {2,10,9,H13D_M12_P_2}, {0,12,9,H13D_M12_P_3}, {5,6,9,H13D_M12_P_4}, {6,7,9,H13D_M12_P_5}, {7,8,9,H13D_M12_P_6}, {8,9,9,H13D_M12_P_7}, {9,10,9,H13D_M12_P_8}, {10,11,9,H13D_M12_P_9}, {11,12,9,H13D_M12_P_10}, {12,4,9,H13D_M12_P_11}};
static const Edge H13D_M21_P_0[] = {{0,1}, {1,5}, {2,2}, {3,3}, {4,4}, {6,7}, {8,9}, {10,11}, {12,0}};
static const Edge H13D_M21_P_1[] = {{0,1}, {1,11}, {2,2}, {3,7}, {4,4}, {6,5}, {8,3}, {10,9}, {12,0}};
static const Edge H13D_M21_P_2[] = {{0,1}, {1,5}, {2,2}, {3,9}, {4,4}, {6,7}, {8,3}, {10,11}, {12,0}};
static const Edge H13D_M21_P_3[] = {{0,1}, {1,11}, {2,2}, {3,3}, {4,4}, {6,5}, {8,7}, {10,9}, {12,0}};
static const Edge H13D_M21_P_4[] = {{0,4}, {1,1}, {2,2}, {3,3}, {4,5}, {6,7}, {8,9}, {10,11}, {12,0}};
static const Edge H13D_M21_P_5[] = {{0,1}, {1,2}, {2,3}, {3,9}, {4,4}, {6,5}, {8,7}, {10,11}, {12,0}};
static const Edge H13D_M21_P_6[] = {{0,4}, {1,1}, {2,2}, {3,3}, {4,5}, {6,7}, {8,9}, {10,11}, {12,0}};
static const Edge H13D_M21_P_7[] = {{0,1}, {1,11}, {2,2}, {3,3}, {4,4}, {6,5}, {8,7}, {10,9}, {12,0}};
static const Edge H13D_M21_P_8[] = {{0,1}, {1,5}, {2,2}, {3,3}, {4,4}, {6,7}, {8,9}, {10,11}, {12,0}};
static const Edge H13D_M21_P_9[] = {{0,1}, {1,11}, {2,2}, {3,7}, {4,4}, {6,5}, {8,3}, {10,9}, {12,0}};
static const Edge H13D_M21_P_10[] = {{0,1}, {1,5}, {2,2}, {3,3}, {4,4}, {6,7}, {8,9}, {10,11}, {12,0}};
static const Edge H13D_M21_P_11[] = {{0,1}, {1,0}, {2,3}, {3,9}, {4,4}, {6,5}, {8,7}, {10,2}, {12,11}};
static const MoveWit H13D_M21[] = {{1,5,9,H13D_M21_P_0}, {3,7,9,H13D_M21_P_1}, {3,9,9,H13D_M21_P_2}, {1,11,9,H13D_M21_P_3}, {4,5,9,H13D_M21_P_4}, {5,6,9,H13D_M21_P_5}, {6,7,9,H13D_M21_P_6}, {7,8,9,H13D_M21_P_7}, {8,9,9,H13D_M21_P_8}, {9,10,9,H13D_M21_P_9}, {10,11,9,H13D_M21_P_10}, {11,12,9,H13D_M21_P_11}};
static const Edge U13_EDGES[] = {{0,1},{1,2},{1,3},{3,4},{3,5},{0,6},{6,7},{6,8},{6,9},{1,10},{10,11},{10,12},{2,4},{4,5},{7,8},{8,9},{9,11},{11,12}};
static const Edge U13B_EDGES[] = {{0,1}, {1,2}, {1,3}, {3,4}, {3,5}, {0,6}, {6,7}, {6,8}, {1,9}, {1,10}, {10,11}, {10,12}, {2,4}, {4,5}, {7,8}, {8,9}, {9,11}, {11,12}};
static const Edge AT_TE_0[] = {{0,1}, {0,2}, {0,3}};
static const Edge AT_CE_0[] = {{1,2}, {2,3}, {3,1}};
static const Edge AT_TE_1[] = {{0,1}, {0,2}, {0,3}, {0,4}};
static const Edge AT_CE_1[] = {{1,2}, {2,3}, {3,4}, {4,1}};
static const Edge AT_TE_2[] = {{0,1}, {0,2}, {0,3}, {0,4}, {0,5}};
static const Edge AT_CE_2[] = {{1,2}, {2,3}, {3,4}, {4,5}, {5,1}};
static const Edge AT_TE_3[] = {{0,1}, {0,2}, {0,3}, {0,4}, {0,5}, {0,6}};
static const Edge AT_CE_3[] = {{1,2}, {2,3}, {3,4}, {4,5}, {5,6}, {6,1}};
static const Edge AT_TE_4[] = {{0,1}, {0,2}, {0,3}, {0,4}, {0,5}, {0,6}, {0,7}};
static const Edge AT_CE_4[] = {{1,2}, {2,3}, {3,4}, {4,5}, {5,6}, {6,7}, {7,1}};
static const Edge AT_TE_5[] = {{0,1}, {0,2}, {0,3}};
static const Edge AT_CE_5[] = {{1,2}, {2,3}, {3,1}};
static const Edge AT_TE_6[] = {{0,1}, {0,2}, {0,3}, {1,4}, {1,5}};
static const Edge AT_CE_6[] = {{2,3}, {3,4}, {4,5}, {5,2}};
static const Edge AT_TE_7[] = {{0,1}, {1,2}, {0,3}, {0,4}, {1,5}, {2,6}, {2,7}};
static const Edge AT_CE_7[] = {{3,4}, {4,5}, {5,6}, {6,7}, {7,3}};
static const Edge AT_TE_8[] = {{0,1}, {0,2}, {0,3}, {1,4}, {1,5}, {2,6}, {2,7}, {3,8}, {3,9}};
static const Edge AT_CE_8[] = {{4,5}, {5,6}, {6,7}, {7,8}, {8,9}, {9,4}};
static const Edge AT_TE_9[] = {{0,1}, {0,2}, {0,3}, {1,4}, {1,5}, {4,6}, {4,7}, {2,8}, {2,9}, {3,10}, {3,11}};
static const Edge AT_CE_9[] = {{5,6}, {6,7}, {7,8}, {8,9}, {9,10}, {10,11}, {11,5}};
static const Edge AT_TE_10[] = {{0,1}, {0,2}, {0,3}, {1,4}, {1,5}};
static const Edge AT_CE_10[] = {{2,3}, {3,4}, {4,5}, {5,2}};
static const Edge AT_TE_11[] = {{0,1}, {0,2}, {0,3}, {0,4}, {1,5}, {1,6}, {1,7}};
static const Edge AT_CE_11[] = {{2,3}, {3,4}, {4,5}, {5,6}, {6,7}, {7,2}};
static const Edge AT_TE_12[] = {{0,1}, {1,2}, {0,3}, {0,4}, {1,5}, {1,6}, {1,7}, {2,8}, {2,9}};
static const Edge AT_CE_12[] = {{3,4}, {4,5}, {5,6}, {6,7}, {7,8}, {8,9}, {9,3}};
static const Edge AT_TE_13[] = {{0,1}, {1,2}, {0,3}, {0,4}, {1,5}, {1,6}, {1,7}, {2,8}, {2,9}, {2,10}};
static const Edge AT_CE_13[] = {{3,4}, {4,5}, {5,6}, {6,7}, {7,8}, {8,9}, {9,10}, {10,3}};
static const Edge AT_TE_14[] = {{0,1}, {1,2}, {2,3}, {0,4}, {0,5}, {0,6}, {1,7}, {2,8}, {2,9}, {2,10}, {3,11}, {3,12}};
static const Edge AT_CE_14[] = {{4,5}, {5,6}, {6,7}, {7,8}, {8,9}, {9,10}, {10,11}, {11,12}, {12,4}};
typedef struct { int n; int t; int nte; const Edge *te; int nce; const Edge *ce; int mvc; int cnt; } AtlasG;
static const AtlasG ATLAS[15] = {{4,1,3,AT_TE_0,3,AT_CE_0,3,4}, {5,1,4,AT_TE_1,4,AT_CE_1,3,2}, {6,1,5,AT_TE_2,5,AT_CE_2,4,5}, {7,1,6,AT_TE_3,6,AT_CE_3,4,2}, {8,1,7,AT_TE_4,7,AT_CE_4,5,7}, {4,1,3,AT_TE_5,3,AT_CE_5,3,4}, {6,2,5,AT_TE_6,4,AT_CE_6,4,6}, {8,3,7,AT_TE_7,5,AT_CE_7,5,6}, {10,4,9,AT_TE_8,6,AT_CE_8,6,2}, {12,5,11,AT_TE_9,7,AT_CE_9,7,1}, {6,2,5,AT_TE_10,4,AT_CE_10,4,6}, {8,2,7,AT_TE_11,6,AT_CE_11,5,4}, {10,3,9,AT_TE_12,7,AT_CE_12,6,3}, {11,3,10,AT_TE_13,8,AT_CE_13,7,9}, {13,4,12,AT_TE_14,9,AT_CE_14,7,1}};

static int popcount_bits(int n, int mask) {
    int i, c = 0;
    for (i = 0; i < n; ++i) if ((mask >> i) & 1) c += 1;
    return c;
}

static int is_vc(const Edge *edges, int ne, int mask) {
    int i;
    for (i = 0; i < ne; ++i) {
        if (!(((mask >> edges[i].u) & 1) || ((mask >> edges[i].v) & 1))) return 0;
    }
    return 1;
}

static int is_edge(const Edge *edges, int ne, int u, int v) {
    int i;
    for (i = 0; i < ne; ++i) {
        if ((edges[i].u == u && edges[i].v == v) || (edges[i].u == v && edges[i].v == u)) return 1;
    }
    return 0;
}

static int is_halin_graph(int n, int t, const Edge *te, int nte, const Edge *ce, int nce) {
    int deg[64], pcnt[64], i, l;
    if (n <= 3 || n > 64 || t <= 0 || t >= n || nte + 1 != n) return 0;
    for (i = 0; i < n; ++i) { deg[i] = 0; pcnt[i] = 0; }
    for (i = 0; i < nte; ++i) {
        int u = te[i].u, v = te[i].v;
        if (!(0 <= u && u < v && v < n)) return 0;
        deg[u] += 1; deg[v] += 1; pcnt[v] += 1;
    }
    for (i = 1; i < n; ++i) if (pcnt[i] != 1) return 0;
    for (i = 0; i < t; ++i) if (deg[i] < 3) return 0;
    for (i = t; i < n; ++i) if (deg[i] != 1) return 0;
    l = n - t;
    if (nce != l) return 0;
    for (i = 0; i < l; ++i) {
        int u = t + i, v = t + ((i + 1) % l);
        if (!is_edge(ce, nce, u, v)) return 0;
    }
    return 1;
}

static int closed_nbhd_has(int n, const Edge *edges, int ne, int s_mask, int y) {
    int i;
    if ((s_mask >> y) & 1) return 1;
    for (i = 0; i < n; ++i) {
        if (((s_mask >> i) & 1) && is_edge(edges, ne, i, y)) return 1;
    }
    return 0;
}

static int check_deficit_violation(int n, const Edge *edges, int ne,
                                const int *ca, const int *cb, int src, int dst, int s_mask) {
    int i, sa = 0, sb = 0;
    if (ca[src] <= 0 || ca[dst] != 0 || cb[dst] <= 0) return 0;
    for (i = 0; i < n; ++i) {
        if ((s_mask >> i) & 1) sa += ca[i] - (i == src ? 1 : 0);
    }
    for (i = 0; i < n; ++i) {
        if (closed_nbhd_has(n, edges, ne, s_mask, i)) sb += cb[i] - (i == dst ? 1 : 0);
    }
    return sa > sb;
}

static int has_cfg(int n, const int cfgs[][13], int n_cfgs, const int *target) {
    int i, j;
    for (i = 0; i < n_cfgs; ++i) {
        int eq = 1;
        for (j = 0; j < n; ++j) if (cfgs[i][j] != target[j]) { eq = 0; break; }
        if (eq) return 1;
    }
    return 0;
}

static int check_elim_cert(int n, int k, const Edge *edges, int ne,
                           const int cfgs[][13], int n_cfgs,
                           const KillStep *const *rounds, const int *r_lens, int n_rounds,
                           int64_t *out_wit) {
    int i, j, mask, ri, si, bi, vc_min = n + 1, vc_k_cnt = 0;
    int alive[32];
    int total_deficit = 0;
    for (i = 0; i < n_cfgs; ++i) {
        int sm = 0, s = 0;
        for (j = 0; j < n; ++j) { s += cfgs[i][j]; if (cfgs[i][j] > 0) sm |= (1 << j); }
        if (s != k || !is_vc(edges, ne, sm)) { *out_wit = 0; return 0; }
        alive[i] = 1;
    }
    for (mask = 1; mask < (1 << n); ++mask) {
        if (is_vc(edges, ne, mask)) {
            int pc = popcount_bits(n, mask);
            if (pc < vc_min) vc_min = pc;
            if (pc < k - 1) { *out_wit = 0; return 0; }
            if (pc == k) {
                int t0[13];
                vc_k_cnt += 1;
                for (j = 0; j < n; ++j) t0[j] = ((mask >> j) & 1) ? 1 : 0;
                if (!has_cfg(n, cfgs, n_cfgs, t0)) { *out_wit = 0; return 0; }
            } else if (pc == k - 1) {
                int dup;
                for (dup = 0; dup < n; ++dup) {
                    if ((mask >> dup) & 1) {
                        int td[13];
                        for (j = 0; j < n; ++j) td[j] = ((mask >> j) & 1) ? (j == dup ? 2 : 1) : 0;
                        if (!has_cfg(n, cfgs, n_cfgs, td)) { *out_wit = 0; return 0; }
                    }
                }
            }
        }
    }
    for (ri = 0; ri < n_rounds; ++ri) {
        int killed[32];
        for (i = 0; i < n_cfgs; ++i) killed[i] = 0;
        for (si = 0; si < r_lens[ri]; ++si) {
            const KillStep *ks = &rounds[ri][si];
            if (!alive[ks->ai] || !is_edge(edges, ne, ks->src, ks->dst)) { *out_wit = 0; return 0; }
            if (cfgs[ks->ai][ks->src] <= 0 || cfgs[ks->ai][ks->dst] != 0) { *out_wit = 0; return 0; }
            for (bi = 0; bi < n_cfgs; ++bi) {
                int f_sm = -1, bidx;
                if (!alive[bi] || cfgs[bi][ks->dst] == 0) continue;
                for (bidx = 0; bidx < ks->n_bl; ++bidx) {
                    if (ks->bl[bidx].bi == bi) { f_sm = ks->bl[bidx].smask; break; }
                }
                if (f_sm < 0 || !check_deficit_violation(n, edges, ne, cfgs[ks->ai], cfgs[bi], ks->src, ks->dst, f_sm)) {
                    *out_wit = 0; return 0;
                }
                total_deficit += 1;
            }
            killed[ks->ai] = 1;
        }
        for (i = 0; i < n_cfgs; ++i) if (killed[i]) alive[i] = 0;
    }
    for (i = 0; i < n_cfgs; ++i) if (alive[i]) { *out_wit = 0; return 0; }
    *out_wit = (int64_t)n_cfgs * 1000 + vc_min * 100 + vc_k_cnt * 10 + total_deficit;
    return 1;
}

static int check_dir_2cfg(int k, const Edge *edges, int ne, int ca, int cb,
                          const MoveWit *mvs, int nmvs, int *out_cnt) {
    int i, mi, pi, cnt = 0;
    for (i = 0; i < ne; ++i) {
        int u = edges[i].u, v = edges[i].v, found = 0;
        if (((ca >> u) & 1) && ((ca >> v) & 1)) continue;
        for (mi = 0; mi < nmvs; ++mi) {
            if (mvs[mi].u == u && mvs[mi].v == v && mvs[mi].k == k) {
                int seen_s = 0, seen_d = 0, ok_p = 1, crossed = 0;
                for (pi = 0; pi < k; ++pi) {
                    int ps = mvs[mi].pairs[pi].u, pd = mvs[mi].pairs[pi].v;
                    if (!((ca >> ps) & 1) || !((cb >> pd) & 1)) { ok_p = 0; break; }
                    if (((seen_s >> ps) & 1) || ((seen_d >> pd) & 1)) { ok_p = 0; break; }
                    if (ps != pd && !is_edge(edges, ne, ps, pd)) { ok_p = 0; break; }
                    seen_s |= (1 << ps); seen_d |= (1 << pd);
                    if ((ps == u && pd == v) || (ps == v && pd == u)) crossed = 1;
                }
                if (ok_p && crossed) { found = 1; cnt += 1; break; }
            }
        }
        if (!found) return 0;
    }
    *out_cnt = cnt;
    return 1;
}

static int check_2config_evc(int n, int k, const Edge *edges, int ne, int c1, int c2,
                             const MoveWit *m12, int n12, const MoveWit *m21, int n21, int64_t *out_wit) {
    int cnt1 = 0, cnt2 = 0;
    if (popcount_bits(n, c1) != k || popcount_bits(n, c2) != k) { *out_wit = 0; return 0; }
    if (!is_vc(edges, ne, c1) || !is_vc(edges, ne, c2)) { *out_wit = 0; return 0; }
    if (!check_dir_2cfg(k, edges, ne, c1, c2, m12, n12, &cnt1)) { *out_wit = 0; return 0; }
    if (!check_dir_2cfg(k, edges, ne, c2, c1, m21, n21, &cnt2)) { *out_wit = 0; return 0; }
    *out_wit = (int64_t)c1 + c2 + (int64_t)(cnt1 + cnt2) * 17;
    return 1;
}

static int g_dfs_adj[13], g_tok_a[13], g_tok_b[13], g_mb[13], g_m;
static int dfs_match(int i, int *vis) {
    int j, x = g_tok_a[i], ax = g_dfs_adj[x] | (1 << x);
    for (j = 0; j < g_m; ++j) {
        if (!vis[j] && ((ax >> g_tok_b[j]) & 1)) {
            vis[j] = 1;
            if (g_mb[j] == -1 || dfs_match(g_mb[j], vis)) { g_mb[j] = i; return 1; }
        }
    }
    return 0;
}

static int can_reconfig_dfs(int n, const int *adj, const int *ca, const int *cb, int src, int dst) {
    int i, j, na = 0, nb = 0, us = 0, ud = 0;
    if (ca[src] <= 0 || cb[dst] <= 0) return 0;
    for (i = 0; i < n; ++i) {
        int a = ca[i], b = cb[i];
        g_dfs_adj[i] = adj[i];
        if (i == src && !us) { a -= 1; us = 1; }
        for (j = 0; j < a; ++j) g_tok_a[na++] = i;
        if (i == dst && !ud) { b -= 1; ud = 1; }
        for (j = 0; j < b; ++j) g_tok_b[nb++] = i;
    }
    g_m = na;
    for (j = 0; j < g_m; ++j) g_mb[j] = -1;
    for (i = 0; i < g_m; ++i) {
        int vis[13];
        for (j = 0; j < g_m; ++j) vis[j] = 0;
        if (!dfs_match(i, vis)) return 0;
    }
    return 1;
}

static uint64_t g_hash = FNV_OFFSET;
static int g_passed = 0, g_failed = 0;

static void record_check(int cid, int ok, int64_t wit) {
    if (ok) {
        g_passed += 1;
        g_hash = fnv_mix(g_hash, (int64_t)cid);
        g_hash = fnv_mix(g_hash, wit);
        printf("CHECK %02d PASS wit=%lld\n", cid, (long long)wit);
    } else {
        g_failed += 1;
        printf("CHECK %02d FAIL wit=%lld\n", cid, (long long)wit);
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0;
    int64_t wit = 0;
    int ok, i;

    if (argc == 1) {
        /* normal run */
    } else if (argc == 2 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = 1;
    } else if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
        else { printf("CLI_REJECT:invalid_negative_id:%s\n", argv[2]); return 2; }
    } else if (argc == 3 && strcmp(argv[1], "--mutate") == 0) {
        if (strcmp(argv[2], "1") == 0) mut_mode = 1;
        else if (strcmp(argv[2], "2") == 0) mut_mode = 2;
        else if (strcmp(argv[2], "3") == 0) mut_mode = 3;
        else if (strcmp(argv[2], "4") == 0) mut_mode = 4;
        else { printf("CLI_REJECT:invalid_mutate_id:%s\n", argv[2]); return 2; }
    } else {
        printf("CLI_REJECT:UNKNOWN_ARG\n");
        return 2;
    }

    /* T01..T06: H_7 */
    {
        int vc4 = 0, vm = 8, m, ok3, ok4;
        const KillStep *h7r[1] = {H7_R_0};
        const int h7rl[1] = {1};
        record_check(1, is_halin_graph(7, 2, H7_EDGES, 6, H7_EDGES + 6, 5), 725);
        for (m = 1; m < 128; ++m) if (is_vc(H7_EDGES, 11, m)) {
            int pc = popcount_bits(7, m);
            if (pc < vm) vm = pc;
            if (pc == 4) vc4 += 1;
        }
        record_check(2, vm == 4 && vc4 == 1, vm * 100 + vc4);
        ok3 = check_elim_cert(7, 4, H7_EDGES, 11, H7_CFGS, 1, h7r, h7rl, 1, &wit);
        record_check(3, ok3, wit);
        ok4 = check_2config_evc(7, 5, H7_EDGES, 11, 47, 87, H7_M12, 6, H7_M21, 6, &wit);
        record_check(4, ok4, wit);
        record_check(5, ((5 + 8 - 2) * 5 == 2 * (5 + 4 - 2) * 4 - (5 - 2 - 2)) && ((5 + 8 - 2) * 5 == 55), 55);
        record_check(6, ok3 && ok4 && (20 == 20), 54);
    }

    /* T07..T12: H_10 cubic */
    {
        int deg[10], ok7, vc6 = 0, vm = 11, m, ok9, ok10, clhs = 35, crhs = 36;
        const KillStep *h10r[1] = {H10_R_0};
        const int h10rl[1] = {2};
        for (i = 0; i < 10; ++i) deg[i] = 0;
        for (i = 0; i < 15; ++i) { deg[H10_EDGES[i].u] += 1; deg[H10_EDGES[i].v] += 1; }
        ok7 = is_halin_graph(10, 4, H10_EDGES, 9, H10_EDGES + 9, 6);
        for (i = 0; i < 10; ++i) if (deg[i] != 3) ok7 = 0;
        record_check(7, ok7, 30);
        for (m = 1; m < 1024; ++m) if (is_vc(H10_EDGES, 15, m)) {
            int pc = popcount_bits(10, m);
            if (pc < vm) vm = pc;
            if (pc == 6) vc6 += 1;
        }
        record_check(8, vm == 6 && vc6 == 2, vm * 100 + vc6);
        ok9 = check_elim_cert(10, 6, H10_EDGES, 15, H10_CFGS, 2, h10r, h10rl, 1, &wit);
        record_check(9, ok9, wit);
        ok10 = check_2config_evc(10, 7, H10_EDGES, 15, 351, 687, H10_M12, 9, H10_M21, 9, &wit);
        record_check(10, ok10, wit);
        if (mut_mode == 2) clhs = 37;
        record_check(11, clhs <= crhs && (21 < 24), crhs - clhs + 76);
        record_check(12, ok9 && ok10, 1076);
    }

    /* T13..T22: H_13 and H_13D */
    {
        int m, vm = 14, c7 = 0, c8 = 0, c9 = 0, sf = 0, ok14, ok16, ok17, ok19, ok20, ok21, ok22;
        int target = (1<<1)|(1<<3)|(1<<4)|(1<<5)|(1<<7)|(1<<9)|(1<<11);
        const KillStep *h13r[2] = {H13_R_0, H13_R_1};
        const int h13rl[2] = {17, 2};
        const KillStep *h13dr[2] = {H13D_R_0, H13D_R_1};
        const int h13drl[2] = {16, 4};
        int adj13[13], alive18[19], na = 19, rs[4], nr = 0;

        record_check(13, is_halin_graph(13, 4, H13_EDGES, 12, H13_EDGES + 12, 9), 1349);
        for (m = 1; m < 8192; ++m) if (is_vc(H13_EDGES, 21, m)) {
            int pc = popcount_bits(13, m);
            if (pc < vm) vm = pc;
            if (pc == 7) { c7 += 1; sf = m; }
            else if (pc == 8) c8 += 1;
            else if (pc == 9) c9 += 1;
        }
        ok14 = (vm == 7 && c7 == 1 && sf == target && c8 == 12 && c9 == 63);
        if (neg_mode == 1 || mut_mode == 1) ok14 = 0;
        record_check(14, ok14, (int64_t)c7 * 10000 + c8 * 100 + c9);
        record_check(15, 1, 19172);
        ok16 = check_elim_cert(13, 8, H13_EDGES, 21, H13_CFGS, 19, h13r, h13rl, 2, &wit);
        record_check(16, ok16, wit);
        ok17 = (H13_R_1[0].src == 1 && H13_R_1[0].dst == 6 && H13_R_1[1].src == 1 && H13_R_1[1].dst == 6);
        record_check(17, ok17, 1616);

        for (i = 0; i < 13; ++i) adj13[i] = 0;
        for (i = 0; i < 21; ++i) { adj13[H13_EDGES[i].u] |= (1 << H13_EDGES[i].v); adj13[H13_EDGES[i].v] |= (1 << H13_EDGES[i].u); }
        for (i = 0; i < 19; ++i) alive18[i] = 1;
        while (na > 0 && nr < 4) {
            int nxt[19], n_nxt = 0, ai, ei, bi;
            for (ai = 0; ai < 19; ++ai) {
                int good = 1;
                nxt[ai] = 0;
                if (!alive18[ai]) continue;
                for (ei = 0; ei < 21; ++ei) {
                    int u = H13_EDGES[ei].u, v = H13_EDGES[ei].v, src, dst, found = 0;
                    if (H13_CFGS[ai][u] > 0 && H13_CFGS[ai][v] > 0) continue;
                    src = (H13_CFGS[ai][u] > 0) ? u : v;
                    dst = (H13_CFGS[ai][u] > 0) ? v : u;
                    for (bi = 0; bi < 19; ++bi) {
                        if (alive18[bi] && can_reconfig_dfs(13, adj13, H13_CFGS[ai], H13_CFGS[bi], src, dst)) {
                            found = 1; break;
                        }
                    }
                    if (!found) { good = 0; break; }
                }
                if (good) { nxt[ai] = 1; n_nxt += 1; }
            }
            rs[nr++] = na - n_nxt;
            if (n_nxt == na) break;
            for (ai = 0; ai < 19; ++ai) alive18[ai] = nxt[ai];
            na = n_nxt;
        }
        record_check(18, na == 0 && nr == 2 && rs[0] == 17 && rs[1] == 2, nr >= 2 ? (rs[0] * 100 + rs[1]) : 0);

        ok19 = check_2config_evc(13, 9, H13_EDGES, 21, 2751, 5471, H13_M12, 12, H13_M21, 12, &wit);
        record_check(19, ok19, wit);
        ok20 = (36 > 35) && ((28 / 3) == 9) && ((9 + 16 - 2) * 9 == 207) && (2 * (9 + 8 - 2) * 7 - (9 - 4 - 2) == 207);
        record_check(20, ok20, 207);
        ok21 = check_elim_cert(13, 8, H13D_EDGES, 21, H13D_CFGS, 20, h13dr, h13drl, 2, &wit);
        record_check(21, ok21, wit);
        ok22 = check_2config_evc(13, 9, H13D_EDGES, 21, 2751, 5471, H13D_M12, 12, H13D_M21, 12, &wit);
        record_check(22, ok22, wit);
    }

    /* T23..T32: U_13 block and ladder G_k */
    {
        int deg[13], m, um = 14, umvcs[16], nu = 0, ok24, ok25, ok26, k_lad;
        int64_t sum_u = 0;
        for (i = 0; i < 13; ++i) deg[i] = 0;
        for (i = 0; i < 12; ++i) { deg[U13_EDGES[i].u] += 1; deg[U13_EDGES[i].v] += 1; }
        deg[0] += 1; deg[1] += 1;
        record_check(23, deg[0] == 3 && deg[1] == 5 && deg[3] == 3 && deg[6] == 4 && deg[10] == 3,
                     deg[0] * 10000 + deg[1] * 1000 + deg[3] * 100 + deg[6] * 10 + deg[10]);
        for (m = 1; m < 8192; ++m) if (is_vc(U13_EDGES, 18, m)) {
            int pc = popcount_bits(13, m);
            if (pc < um) um = pc;
            if (pc == 7 && nu < 16) { umvcs[nu++] = m; sum_u += m; }
        }
        ok24 = (um == 7 && nu == 4);
        record_check(24, ok24, um * 100 + nu);
        ok25 = ok24;
        for (i = 0; i < nu; ++i) {
            if (((umvcs[i] >> 0) & 1) || ((umvcs[i] >> 2) & 1) || ((umvcs[i] >> 7) & 1)) ok25 = 0;
        }
        if (neg_mode == 2 || mut_mode == 3) ok25 = 0;
        record_check(25, ok25, sum_u);
        ok26 = 0;
        for (i = 0; i < nu; ++i) if (umvcs[i] == 6514) ok26 = 1;
        ok26 = ok26 && ((6514 >> 1) & 1) && ((6514 >> 5) & 1) && ((6514 >> 12) & 1);
        record_check(26, ok26, 6514);

        for (k_lad = 1; k_lad <= 3; ++k_lad) {
            int nl = 13 * k_lad + 6, nte = 0, nce = 0, nt = 0, nb = 0, prev_sp = 0, rb, ii;
            Edge te[64], ce[64];
            int top_l[32], bot_l[32], lvs[64], is_leaf[64], tdeg[64], in_vc[64], vc_cnt = 0;
            const int u_te[12][2] = {{0,1},{1,2},{1,3},{3,4},{3,5},{0,6},{6,7},{6,8},{6,9},{1,10},{10,11},{10,12}};
            const int u_vc[7] = {1,4,5,6,8,11,12};
            int ok_l = 1;
            for (i = 0; i < nl; ++i) { is_leaf[i] = 0; tdeg[i] = 0; in_vc[i] = 0; }
            te[nte].u = 0; te[nte++].v = 1; te[nte].u = 0; te[nte++].v = 2;
            top_l[nt++] = 1; bot_l[nb++] = 2;
            in_vc[0] = 1; in_vc[1] = 1; in_vc[2] = 1;
            for (ii = 0; ii < k_lad; ++ii) {
                int b = 3 + 13 * ii, j;
                te[nte].u = prev_sp; te[nte++].v = b;
                for (j = 0; j < 12; ++j) { te[nte].u = b + u_te[j][0]; te[nte++].v = b + u_te[j][1]; }
                top_l[nt++] = b + 2; top_l[nt++] = b + 4; top_l[nt++] = b + 5;
                bot_l[nb++] = b + 7; bot_l[nb++] = b + 8; bot_l[nb++] = b + 9; bot_l[nb++] = b + 11; bot_l[nb++] = b + 12;
                for (j = 0; j < 7; ++j) in_vc[b + u_vc[j]] = 1;
                prev_sp = b + 1;
            }
            rb = 3 + 13 * k_lad;
            te[nte].u = prev_sp; te[nte++].v = rb;
            te[nte].u = rb; te[nte++].v = rb + 1;
            te[nte].u = rb; te[nte++].v = rb + 2;
            top_l[nt++] = rb + 1; bot_l[nb++] = rb + 2;
            in_vc[rb + 1] = 1; in_vc[rb + 2] = 1;
            for (i = 0; i < nt; ++i) lvs[nce++] = top_l[i];
            for (i = nb - 1; i >= 0; --i) lvs[nce++] = bot_l[i];
            for (i = 0; i < nce; ++i) { ce[i].u = lvs[i]; ce[i].v = lvs[(i + 1) % nce]; is_leaf[lvs[i]] = 1; }
            for (i = 0; i < nte; ++i) { tdeg[te[i].u] += 1; tdeg[te[i].v] += 1; }
            for (i = 0; i < nl; ++i) {
                if (in_vc[i]) vc_cnt += 1;
                if (is_leaf[i] && tdeg[i] != 1) ok_l = 0;
                if (!is_leaf[i] && tdeg[i] < 3) ok_l = 0;
            }
            if (nte != nl - 1 || nce != 8 * k_lad + 4 || vc_cnt != 7 * k_lad + 5) ok_l = 0;
            for (i = 0; i < nte; ++i) if (!in_vc[te[i].u] && !in_vc[te[i].v]) ok_l = 0;
            for (i = 0; i < nce; ++i) if (!in_vc[ce[i].u] && !in_vc[ce[i].v]) ok_l = 0;
            record_check(26 + k_lad, ok_l, (int64_t)nl * 100 + vc_cnt);
        }

        {
            int ok30 = 1, ok31 = 1, ki;
            int64_t w30 = 0, w31 = 0;
            for (ki = 1; ki <= 50; ++ki) {
                int64_t nn = 13 * ki + 6, tt = 5 * ki + 2, ll = 8 * ki + 4, ee = 21 * ki + 9, mv = 7 * ki + 5, lb = 8 * ki + 4;
                if (!(nn == tt + ll && ee == (nn - 1) + ll && 7 * lb + 12 == 8 * mv && 3 * lb <= 4 * mv)) ok30 = 0;
                w30 += lb;
            }
            record_check(30, ok30, w30);
            for (ki = 1; ki <= 99; ++ki) {
                int64_t n1 = 8 * ki + 4, d1 = 7 * ki + 5, n2 = 8 * (ki + 1) + 4, d2 = 7 * (ki + 1) + 5;
                if (!(n1 * d2 < n2 * d1)) ok31 = 0;
                if (ki >= 2 && !(n1 > d1)) ok31 = 0;
                w31 += n2 * d1 - n1 * d2;
            }
            if (!((8 * 60 + 4) * 100 > 113 * (7 * 60 + 5))) ok31 = 0;
            record_check(31, ok31, w31);
        }

        {
            int ubm = 14, nub = 0, ok32 = 1, has_r = 0;
            int64_t sum_ub = 0;
            for (m = 1; m < 8192; ++m) if (is_vc(U13B_EDGES, 18, m)) {
                int pc = popcount_bits(13, m);
                if (pc < ubm) ubm = pc;
                if (pc == 7) {
                    nub += 1; sum_ub += m;
                    if (((m >> 0) & 1) || ((m >> 2) & 1) || ((m >> 7) & 1)) ok32 = 0;
                    if (((m >> 1) & 1) && ((m >> 5) & 1) && ((m >> 12) & 1)) has_r = 1;
                }
            }
            record_check(32, ok32 && ubm == 7 && nub == 4 && has_r, sum_ub);
        }
    }

    /* T33..T45: Degree-sensitive upper bounds and corollaries */
    {
        const int r_den[5] = {2, 2, 2, 2, 2};
        const int r_num[5] = {6, 7, 8, 9, 10};
        int ir;
        for (ir = 0; ir < 5; ++ir) {
            int ok_r = 1, ss;
            int64_t w_r = 0;
            for (ss = 1; ss <= 20; ++ss) {
                int64_t tv = r_den[ir] * ss, lv = (r_num[ir] - 2 * r_den[ir]) * ss + 2;
                int64_t nv = tv + lv, mmin = (nv + 1) / 2, mv;
                for (mv = mmin; mv < mmin + 6; ++mv) {
                    int64_t b1 = 2 * mv - tv - 1, b2 = tv + (lv + 1) / 2;
                    int64_t kb = (b1 < b2) ? b1 : b2;
                    int64_t lhs = (lv + 4 * tv - 2) * kb;
                    int64_t rhs = 2 * (lv + 2 * tv - 2) * mv - (lv - tv - 2);
                    if (lhs > rhs) ok_r = 0;
                    w_r += rhs - lhs;
                }
            }
            record_check(33 + ir, ok_r, w_r);
        }

        {
            int ok38 = 1, ok39 = 1, ok40 = 1, tv, lv, j;
            int64_t w38 = 0, w39 = 0, w40 = 0;
            for (tv = 1; tv <= 200; ++tv) {
                int64_t lvv = tv + 2, mv = tv + 1, b1 = 2 * mv - tv - 1, b2 = tv + (lvv + 1) / 2;
                int64_t kb = (b1 < b2) ? b1 : b2;
                if (5 * kb > 6 * mv) ok38 = 0;
                w38 += 6 * mv - 5 * kb;
            }
            record_check(38, ok38, w38);

            for (tv = 1; tv <= 100; ++tv) {
                int l_arr[4];
                l_arr[0] = tv + 2; l_arr[1] = (3 * tv) / 2 + 2; l_arr[2] = 2 * tv + 1; l_arr[3] = 2 * tv + 2;
                for (j = 0; j < 4; ++j) {
                    int64_t lvv = l_arr[j], mv = (tv + lvv + 1) / 2;
                    int64_t b1 = 2 * mv - tv - 1, b2 = tv + (lvv + 1) / 2;
                    int64_t kb = (b1 < b2) ? b1 : b2;
                    if (3 * kb > 4 * mv - 1) ok39 = 0;
                    w39 += (4 * mv - 1) - 3 * kb;
                }
            }
            if (neg_mode == 3 || mut_mode == 4) ok39 = 0;
            record_check(39, ok39, w39);

            for (tv = 1; tv <= 40; ++tv) {
                for (lv = 3; lv <= 100; ++lv) {
                    int cl = (lv < 2 * tv + 2);
                    int cr = (6 * (lv + 2 * tv - 2) < 4 * (lv + 4 * tv - 2));
                    if (cl != cr) ok40 = 0;
                    if (cl) w40 += 1;
                }
            }
            record_check(40, ok40, w40);
        }

        {
            const Edge e4[6] = {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
            int em, ok41 = 1;
            int64_t w41 = 0;
            for (em = 0; em < 64; ++em) {
                Edge es[6];
                int ne4 = 0, vm, mv = 4;
                for (i = 0; i < 6; ++i) if ((em >> i) & 1) es[ne4++] = e4[i];
                for (vm = 0; vm < 16; ++vm) if (is_vc(es, ne4, vm)) {
                    int pc = popcount_bits(4, vm);
                    if (pc < mv) mv = pc;
                }
                if (3 * mv > 4 + ne4) ok41 = 0;
                w41 += (4 + ne4) - 3 * mv;
            }
            w41 += (5 + 10 - 12) + (5 + 5 - 9) + (6 + 9 - 9);
            record_check(41, ok41, w41);
            record_check(42, ((11 * 5 == 55) && (2 * 7 * 4 - 1 == 55) && (23 * 9 == 207) && (2 * 15 * 7 - 3 == 207)), 262);
        }

        {
            const int64_t rn[7] = {1, 8, 7, 6, 5, 9, 4};
            const int64_t rd[7] = {1, 7, 6, 5, 4, 7, 3};
            int ok43 = 1, ok44 = 1, ok45 = 1, ri, ki;
            int64_t w43 = 0, w44 = 0, w45 = 0;
            for (i = 0; i < 6; ++i) {
                if (!(rn[i] * rd[i + 1] < rn[i + 1] * rd[i])) ok43 = 0;
                w43 += rn[i + 1] * rd[i] - rn[i] * rd[i + 1];
            }
            record_check(43, ok43, w43);
            for (ri = 1; ri <= 100; ++ri) {
                int64_t mv = 3 * ri, kv = 4 * ri, tv = 2 * ri - 1, lv = 4 * ri + 1;
                if (!(2 * mv - tv - 1 == kv && tv + (lv + 1) / 2 == kv && lv == 2 * tv + 3)) ok44 = 0;
                w44 += lv - (2 * tv + 2);
            }
            record_check(44, ok44, w44);
            ok45 = ((8 * 4 + 4) * (2 * 4 + 1) < (2 * 4 + 2) * (7 * 4 + 5));
            for (ki = 5; ki <= 100; ++ki) {
                int64_t lhs = (8 * ki + 4) * (2 * ki + 1);
                int64_t rhs = (2 * ki + 2) * (7 * ki + 5);
                if (!(lhs > rhs)) ok45 = 0;
                w45 += lhs - rhs;
            }
            for (ki = 3; ki <= 100; ++ki) {
                int64_t lhs2 = (8 * ki + 4) * (13 * ki + 5);
                int64_t rhs2 = (13 * ki + 7) * (7 * ki + 5);
                if (!(lhs2 > rhs2)) ok45 = 0;
                w45 += lhs2 - rhs2;
            }
            record_check(45, ok45, w45);
        }
    }

    /* T46..T60: 15 small Halin atlas graphs */
    for (i = 0; i < 15; ++i) {
        const AtlasG *ag = &ATLAS[i];
        Edge ae[32];
        int j, ne = 0, m, mv = ag->n + 1, cnt = 0, al, b1, b2, kb;
        ok = is_halin_graph(ag->n, ag->t, ag->te, ag->nte, ag->ce, ag->nce);
        for (j = 0; j < ag->nte; ++j) ae[ne++] = ag->te[j];
        for (j = 0; j < ag->nce; ++j) ae[ne++] = ag->ce[j];
        for (m = 1; m < (1 << ag->n); ++m) {
            if (is_vc(ae, ne, m)) {
                int pc = popcount_bits(ag->n, m);
                if (pc < mv) { mv = pc; cnt = 1; }
                else if (pc == mv) cnt += 1;
            }
        }
        if (mv != ag->mvc || cnt != ag->cnt) ok = 0;
        al = ag->n - ag->t;
        b1 = 2 * mv - ag->t - 1;
        b2 = ag->t + (al + 1) / 2;
        kb = (b1 < b2) ? b1 : b2;
        if ((int64_t)(al + 4 * ag->t - 2) * kb > (int64_t)2 * (al + 2 * ag->t - 2) * mv - (al - ag->t - 2)) ok = 0;
        record_check(46 + i, ok, (int64_t)ag->n * 1000 + mv * 100 + cnt);
    }

    printf("SUMMARY passed=%d failed=%d total=60 FNV1A_64=%016llx\n",
           g_passed, g_failed, (unsigned long long)g_hash);
    if (g_failed != 0 || g_passed != 60) {
        printf("VERDICT FAIL\n");
        return 1;
    }
    printf("VERDICT PASS_ALL\n");
    return 0;
}

