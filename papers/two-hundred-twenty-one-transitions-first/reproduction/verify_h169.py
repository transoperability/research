"""Pure standard-library exact rational verifier for the 222-plateau breakdown
staircase, all 221 exact jump transitions over 6 <= m <= 5262, the first-ever
reset width L_res = 32 at o = 216 (m = 5141, +24 whiplash, #3 all-time), the
second L_res = 33 at o = 221 (m = 5262, +22 whiplash, tying o = 205), the
all-time record pre-jump width L_pre = 169 at o = 221, double period-121 return
(Blocks 41 and 42) after the sixth period-145 macro-block, twenty-four strict
decreases in L_pre, exact tail invariants across 131 <= m <= 5261 (5131 orders,
212 plateaus, 169x24 + 43x25, density 212/5131, mean 5131/212, slope 10474/5131,
diff from 247/121 = -3/620851), and the 212-for-212 exact sign-biconditional
feedback law.

Scope note: Check 1 certifies the outer positive brackets (c_min-1, c_max+1) and
every interior integer c in [c_min, c_max] at every exact jump pair
(m_j - 1, m_j) for 1 <= j <= 221 (442 windows, 28,577 signs in total).
Check 2 certifies sampled next-gap clearance at k+1 at left/mid/right of each
active window and exhaustively checks the start boundary m = 6. Maximality
outside those three sample points and intermediate non-jump orders are not
exhaustively scanned by this script.

Uses only fractions.Fraction, math.comb, and sys with pure-integer dyadic
floor/ceil enclosure and exact binary-splitting fallback. No floating-point
arithmetic, no assert statements, no file writes.
"""

from fractions import Fraction
from math import comb
import sys


def _bs_sum(terms, lo, hi):
    if lo + 1 == hi:
        return terms[lo]
    mid = (lo + hi) // 2
    n1, d1 = _bs_sum(terms, lo, mid)
    n2, d2 = _bs_sum(terms, mid, hi)
    return (n1 * d2 + n2 * d1, d1 * d2)


def alt_diff_sign(m, k, c):
    """Exact sign (-1, 0, +1) of (-1)^m * Delta^m (k * g_c + f_{c-k, c})(2)
    via pure-integer iterative binomials, on-the-fly 128-bit dyadic
    floor/ceil enclosure, higher-bit retry, and exact binary-splitting fallback.
    Returns 2 if any denominator fails strict positivity (should never happen).
    """
    cm = 1
    bc = comb(c + 1, 2)
    bck = comb(c - k + 1, 2)
    lo_sum = 0
    hi_sum = 0
    for j in range(m + 1):
        a = 2 + j
        wc = bc - c
        if wc <= 0:
            return 2
        bcp = (bc * (c + a)) // c
        num = cm * (k * (bcp - (c + 1)) + (bck - (c - k)))
        if j & 1:
            num = -num
        q, r = divmod(num << 128, wc)
        lo_sum += q
        hi_sum += q + (1 if r else 0)
        if j < m:
            a1 = a + 1
            cm = cm * (m - j) // (j + 1)
            bc = bc * (c + a) // a1
            bck = bck * (c - k + a) // a1
    if lo_sum > 0:
        return 1
    if hi_sum < 0:
        return -1
    # Fallback: build exact term list and retry higher dyadic bits + binary splitting
    terms = []
    cm = 1
    bc = comb(c + 1, 2)
    bcp = comb(c + 2, 2)
    bck = comb(c - k + 1, 2)
    for j in range(m + 1):
        a = 2 + j
        wc = bc - c
        if wc <= 0:
            return 2
        num = cm * (k * (bcp - (c + 1)) + (bck - (c - k)))
        if j & 1:
            num = -num
        terms.append((num, wc))
        cm = cm * (m - j) // (j + 1)
        a1 = a + 1
        bc = bc * (c + a) // a1
        bcp = bcp * (c + 1 + a) // a1
        bck = bck * (c - k + a) // a1
    for bits in (256, 512, 1024, 2048, 4096):
        lo_sum = 0
        hi_sum = 0
        for num, den in terms:
            q, r = divmod(num << bits, den)
            lo_sum += q
            hi_sum += q + (1 if r else 0)
        if lo_sum > 0:
            return 1
        if hi_sum < 0:
            return -1
    tn, td = _bs_sum(terms, 0, len(terms))
    if td <= 0:
        return 2
    return 1 if tn > 0 else (-1 if tn < 0 else 0)


# Exact jump transitions:
# (m_jump, o_new, k_pre, cmin_pre, cmax_pre, k_res, cmin_res, cmax_res)
TRANSITIONS = [
    (10, 1, 8, 14, 24, 11, 21, 23),
    (17, 2, 23, 31, 41, 26, 38, 40),
    (25, 3, 40, 50, 60, 43, 56, 58),
    (35, 4, 61, 72, 83, 64, 79, 80),
    (48, 5, 88, 100, 112, 91, 108, 109),
    (65, 6, 123, 137, 151, 126, 145, 147),
    (85, 7, 164, 179, 196, 167, 188, 191),
    (107, 8, 209, 226, 246, 212, 237, 238),
    (131, 9, 258, 277, 301, 261, 290, 292),
    (156, 10, 309, 331, 359, 312, 344, 349),
    (180, 11, 358, 384, 413, 361, 399, 403),
    (204, 12, 407, 436, 468, 410, 453, 456),
    (229, 13, 458, 491, 525, 461, 508, 513),
    (253, 14, 507, 544, 580, 510, 562, 567),
    (277, 15, 556, 597, 634, 559, 616, 620),
    (301, 16, 605, 650, 689, 608, 672, 672),
    (326, 17, 656, 705, 746, 659, 725, 731),
    (350, 18, 705, 758, 801, 708, 779, 785),
    (374, 19, 754, 812, 855, 757, 834, 838),
    (398, 20, 803, 865, 909, 806, 889, 890),
    (423, 21, 854, 920, 967, 857, 942, 949),
    (447, 22, 903, 973, 1021, 906, 996, 1003),
    (471, 23, 952, 1026, 1075, 955, 1050, 1056),
    (495, 24, 1001, 1080, 1130, 1004, 1105, 1108),
    (520, 25, 1052, 1135, 1187, 1055, 1158, 1168),
    (544, 26, 1101, 1188, 1241, 1104, 1213, 1221),
    (568, 27, 1150, 1241, 1295, 1153, 1267, 1274),
    (592, 28, 1199, 1295, 1350, 1202, 1322, 1327),
    (616, 29, 1248, 1348, 1404, 1251, 1377, 1379),
    (641, 30, 1299, 1403, 1461, 1302, 1429, 1439),
    (665, 31, 1348, 1456, 1515, 1351, 1484, 1493),
    (689, 32, 1397, 1510, 1569, 1400, 1538, 1546),
    (713, 33, 1446, 1563, 1624, 1449, 1593, 1598),
    (737, 34, 1495, 1617, 1678, 1498, 1649, 1650),
    (762, 35, 1546, 1672, 1735, 1549, 1700, 1711),
    (786, 36, 1595, 1725, 1789, 1598, 1755, 1764),
    (810, 37, 1644, 1779, 1843, 1647, 1809, 1817),
    (834, 38, 1693, 1832, 1897, 1696, 1864, 1870),
    (858, 39, 1742, 1886, 1951, 1745, 1920, 1922),
    (883, 40, 1793, 1941, 2009, 1796, 1971, 1983),
    (907, 41, 1842, 1994, 2063, 1845, 2026, 2036),
    (931, 42, 1891, 2048, 2117, 1894, 2080, 2089),
    (955, 43, 1940, 2101, 2171, 1943, 2135, 2141),
    (979, 44, 1989, 2155, 2225, 1992, 2191, 2193),
    (1004, 45, 2040, 2210, 2282, 2043, 2242, 2255),
    (1028, 46, 2089, 2263, 2336, 2092, 2296, 2308),
    (1052, 47, 2138, 2317, 2390, 2141, 2351, 2361),
    (1076, 48, 2187, 2370, 2444, 2190, 2406, 2413),
    (1100, 49, 2236, 2424, 2499, 2239, 2462, 2465),
    (1125, 50, 2287, 2479, 2556, 2290, 2513, 2526),
    (1149, 51, 2336, 2532, 2610, 2339, 2567, 2579),
    (1173, 52, 2385, 2586, 2664, 2388, 2622, 2632),
    (1197, 53, 2434, 2639, 2718, 2437, 2677, 2685),
    (1221, 54, 2483, 2693, 2772, 2486, 2733, 2737),
    (1246, 55, 2534, 2748, 2829, 2537, 2784, 2798),
    (1270, 56, 2583, 2802, 2883, 2586, 2838, 2851),
    (1294, 57, 2632, 2855, 2937, 2635, 2893, 2904),
    (1318, 58, 2681, 2909, 2991, 2684, 2948, 2956),
    (1342, 59, 2730, 2962, 3045, 2733, 3004, 3008),
    (1367, 60, 2781, 3017, 3102, 2784, 3054, 3070),
    (1391, 61, 2830, 3071, 3156, 2833, 3109, 3123),
    (1415, 62, 2879, 3125, 3210, 2882, 3164, 3176),
    (1439, 63, 2928, 3178, 3264, 2931, 3219, 3228),
    (1463, 64, 2977, 3232, 3318, 2980, 3275, 3280),
    (1488, 65, 3028, 3287, 3376, 3031, 3325, 3342),
    (1512, 66, 3077, 3340, 3430, 3080, 3380, 3395),
    (1536, 67, 3126, 3394, 3484, 3129, 3435, 3447),
    (1560, 68, 3175, 3448, 3538, 3178, 3490, 3500),
    (1584, 69, 3224, 3501, 3592, 3227, 3546, 3552),
    (1609, 70, 3275, 3556, 3649, 3278, 3596, 3614),
    (1633, 71, 3324, 3610, 3703, 3327, 3651, 3667),
    (1657, 72, 3373, 3664, 3757, 3376, 3706, 3719),
    (1681, 73, 3422, 3717, 3811, 3425, 3761, 3772),
    (1705, 74, 3471, 3771, 3865, 3474, 3817, 3824),
    (1730, 75, 3522, 3826, 3922, 3525, 3867, 3885),
    (1754, 76, 3571, 3880, 3976, 3574, 3922, 3938),
    (1778, 77, 3620, 3933, 4030, 3623, 3977, 3991),
    (1802, 78, 3669, 3987, 4084, 3672, 4032, 4043),
    (1826, 79, 3718, 4041, 4138, 3721, 4087, 4096),
    (1850, 80, 3767, 4094, 4192, 3770, 4145, 4146),
    (1875, 81, 3818, 4149, 4249, 3821, 4193, 4210),
    (1899, 82, 3867, 4203, 4303, 3870, 4247, 4263),
    (1923, 83, 3916, 4257, 4357, 3919, 4303, 4315),
    (1947, 84, 3965, 4310, 4411, 3968, 4358, 4367),
    (1971, 85, 4014, 4364, 4464, 4017, 4415, 4418),
    (1996, 86, 4065, 4419, 4522, 4068, 4463, 4482),
    (2020, 87, 4114, 4473, 4576, 4117, 4518, 4535),
    (2044, 88, 4163, 4526, 4630, 4166, 4573, 4587),
    (2068, 89, 4212, 4580, 4683, 4215, 4629, 4639),
    (2092, 90, 4261, 4634, 4737, 4264, 4685, 4690),
    (2117, 91, 4312, 4689, 4795, 4315, 4734, 4754),
    (2141, 92, 4361, 4742, 4849, 4364, 4789, 4806),
    (2165, 93, 4410, 4796, 4902, 4413, 4844, 4859),
    (2189, 94, 4459, 4850, 4956, 4462, 4900, 4911),
    (2213, 95, 4508, 4904, 5010, 4511, 4956, 4962),
    (2238, 96, 4559, 4958, 5067, 4562, 5005, 5026),
    (2262, 97, 4608, 5012, 5121, 4611, 5060, 5078),
    (2286, 98, 4657, 5066, 5175, 4660, 5115, 5131),
    (2310, 99, 4706, 5120, 5229, 4709, 5171, 5183),
    (2334, 100, 4755, 5173, 5283, 4758, 5227, 5234),
    (2359, 101, 4806, 5228, 5340, 4809, 5276, 5297),
    (2383, 102, 4855, 5282, 5394, 4858, 5331, 5350),
    (2407, 103, 4904, 5336, 5448, 4907, 5386, 5403),
    (2431, 104, 4953, 5389, 5502, 4956, 5441, 5455),
    (2455, 105, 5002, 5443, 5556, 5005, 5497, 5506),
    (2480, 106, 5053, 5498, 5613, 5056, 5547, 5569),
    (2504, 107, 5102, 5552, 5667, 5105, 5602, 5622),
    (2528, 108, 5151, 5606, 5721, 5154, 5657, 5674),
    (2552, 109, 5200, 5659, 5775, 5203, 5712, 5727),
    (2576, 110, 5249, 5713, 5829, 5252, 5768, 5778),
    (2600, 111, 5298, 5767, 5882, 5301, 5825, 5829),
    (2625, 112, 5349, 5822, 5940, 5352, 5872, 5894),
    (2649, 113, 5398, 5875, 5994, 5401, 5928, 5946),
    (2673, 114, 5447, 5929, 6047, 5450, 5983, 5998),
    (2697, 115, 5496, 5983, 6101, 5499, 6039, 6050),
    (2721, 116, 5545, 6037, 6155, 5548, 6096, 6101),
    (2746, 117, 5596, 6092, 6212, 5599, 6143, 6165),
    (2770, 118, 5645, 6145, 6266, 5648, 6198, 6218),
    (2794, 119, 5694, 6199, 6320, 5697, 6254, 6270),
    (2818, 120, 5743, 6253, 6374, 5746, 6309, 6322),
    (2842, 121, 5792, 6307, 6428, 5795, 6366, 6373),
    (2867, 122, 5843, 6362, 6485, 5846, 6414, 6437),
    (2891, 123, 5892, 6415, 6539, 5895, 6469, 6490),
    (2915, 124, 5941, 6469, 6593, 5944, 6525, 6542),
    (2939, 125, 5990, 6523, 6647, 5993, 6580, 6594),
    (2963, 126, 6039, 6577, 6700, 6042, 6637, 6645),
    (2988, 127, 6090, 6632, 6758, 6093, 6685, 6709),
    (3012, 128, 6139, 6685, 6812, 6142, 6740, 6762),
    (3036, 129, 6188, 6739, 6865, 6191, 6795, 6814),
    (3060, 130, 6237, 6793, 6919, 6240, 6851, 6866),
    (3084, 131, 6286, 6847, 6973, 6289, 6907, 6917),
    (3109, 132, 6337, 6901, 7030, 6340, 6956, 6981),
    (3133, 133, 6386, 6955, 7084, 6389, 7011, 7033),
    (3157, 134, 6435, 7009, 7138, 6438, 7066, 7086),
    (3181, 135, 6484, 7063, 7192, 6487, 7122, 7138),
    (3205, 136, 6533, 7117, 7246, 6536, 7178, 7189),
    (3229, 137, 6582, 7171, 7299, 6585, 7236, 7239),
    (3254, 138, 6633, 7225, 7357, 6636, 7282, 7305),
    (3278, 139, 6682, 7279, 7411, 6685, 7337, 7358),
    (3302, 140, 6731, 7333, 7464, 6734, 7392, 7410),
    (3326, 141, 6780, 7387, 7518, 6783, 7448, 7461),
    (3350, 142, 6829, 7441, 7572, 6832, 7506, 7512),
    (3375, 143, 6880, 7495, 7629, 6883, 7552, 7577),
    (3399, 144, 6929, 7549, 7683, 6932, 7608, 7630),
    (3423, 145, 6978, 7603, 7737, 6981, 7663, 7682),
    (3447, 146, 7027, 7657, 7791, 7030, 7719, 7733),
    (3471, 147, 7076, 7711, 7845, 7079, 7776, 7784),
    (3496, 148, 7127, 7765, 7902, 7130, 7823, 7849),
    (3520, 149, 7176, 7819, 7956, 7179, 7878, 7901),
    (3544, 150, 7225, 7873, 8010, 7228, 7934, 7954),
    (3568, 151, 7274, 7927, 8063, 7277, 7990, 8005),
    (3592, 152, 7323, 7981, 8117, 7326, 8046, 8056),
    (3617, 153, 7374, 8036, 8175, 7377, 8094, 8121),
    (3641, 154, 7423, 8089, 8228, 7426, 8149, 8173),
    (3665, 155, 7472, 8143, 8282, 7475, 8205, 8225),
    (3689, 156, 7521, 8197, 8336, 7524, 8261, 8277),
    (3713, 157, 7570, 8251, 8390, 7573, 8317, 8328),
    (3738, 158, 7621, 8306, 8447, 7624, 8365, 8393),
    (3762, 159, 7670, 8360, 8501, 7673, 8420, 8445),
    (3786, 160, 7719, 8413, 8555, 7722, 8476, 8497),
    (3810, 161, 7768, 8467, 8608, 7771, 8531, 8549),
    (3834, 162, 7817, 8521, 8662, 7820, 8588, 8600),
    (3858, 163, 7866, 8575, 8716, 7869, 8646, 8650),
    (3883, 164, 7917, 8630, 8773, 7920, 8691, 8717),
    (3907, 165, 7966, 8684, 8827, 7969, 8746, 8769),
    (3931, 166, 8015, 8737, 8881, 8018, 8802, 8821),
    (3955, 167, 8064, 8791, 8935, 8067, 8858, 8873),
    (3979, 168, 8113, 8845, 8988, 8116, 8916, 8923),
    (4004, 169, 8164, 8900, 9046, 8167, 8962, 8989),
    (4028, 170, 8213, 8954, 9100, 8216, 9017, 9041),
    (4052, 171, 8262, 9008, 9153, 8265, 9073, 9093),
    (4076, 172, 8311, 9061, 9207, 8314, 9129, 9145),
    (4100, 173, 8360, 9115, 9261, 8363, 9186, 9195),
    (4125, 174, 8411, 9170, 9318, 8414, 9232, 9261),
    (4149, 175, 8460, 9224, 9372, 8463, 9288, 9313),
    (4173, 176, 8509, 9278, 9426, 8512, 9343, 9365),
    (4197, 177, 8558, 9332, 9480, 8561, 9399, 9416),
    (4221, 178, 8607, 9386, 9533, 8610, 9456, 9467),
    (4246, 179, 8658, 9440, 9591, 8661, 9503, 9532),
    (4270, 180, 8707, 9494, 9645, 8710, 9559, 9585),
    (4294, 181, 8756, 9548, 9698, 8759, 9614, 9637),
    (4318, 182, 8805, 9602, 9752, 8808, 9670, 9688),
    (4342, 183, 8854, 9656, 9806, 8857, 9727, 9739),
    (4366, 184, 8903, 9710, 9859, 8906, 9787, 9787),
    (4391, 185, 8954, 9764, 9917, 8957, 9829, 9857),
    (4415, 186, 9003, 9818, 9971, 9006, 9885, 9909),
    (4439, 187, 9052, 9872, 10025, 9055, 9941, 9960),
    (4463, 188, 9101, 9926, 10078, 9104, 9997, 10012),
    (4487, 189, 9150, 9980, 10132, 9153, 10056, 10061),
    (4512, 190, 9201, 10034, 10190, 9204, 10100, 10128),
    (4536, 191, 9250, 10088, 10243, 9253, 10156, 10181),
    (4560, 192, 9299, 10142, 10297, 9302, 10212, 10232),
    (4584, 193, 9348, 10196, 10351, 9351, 10268, 10284),
    (4608, 194, 9397, 10250, 10404, 9400, 10325, 10334),
    (4633, 195, 9448, 10305, 10462, 9451, 10371, 10400),
    (4657, 196, 9497, 10359, 10516, 9500, 10426, 10452),
    (4681, 197, 9546, 10412, 10569, 9549, 10482, 10504),
    (4705, 198, 9595, 10466, 10623, 9598, 10538, 10556),
    (4729, 199, 9644, 10520, 10677, 9647, 10596, 10606),
    (4754, 200, 9695, 10575, 10734, 9698, 10642, 10672),
    (4778, 201, 9744, 10629, 10788, 9747, 10697, 10724),
    (4802, 202, 9793, 10683, 10842, 9796, 10753, 10776),
    (4826, 203, 9842, 10737, 10895, 9845, 10809, 10828),
    (4850, 204, 9891, 10791, 10949, 9894, 10866, 10878),
    (4875, 205, 9942, 10845, 11007, 9945, 10912, 10944),
    (4899, 206, 9991, 10899, 11060, 9994, 10968, 10996),
    (4923, 207, 10040, 10953, 11114, 10043, 11024, 11048),
    (4947, 208, 10089, 11007, 11168, 10092, 11080, 11100),
    (4971, 209, 10138, 11061, 11222, 10141, 11137, 11151),
    (4995, 210, 10187, 11115, 11275, 10190, 11196, 11199),
    (5020, 211, 10238, 11169, 11333, 10241, 11239, 11268),
    (5044, 212, 10287, 11223, 11387, 10290, 11294, 11320),
    (5068, 213, 10336, 11277, 11440, 10339, 11350, 11372),
    (5092, 214, 10385, 11331, 11494, 10388, 11407, 11423),
    (5116, 215, 10434, 11385, 11548, 10437, 11465, 11472),
    (5141, 216, 10485, 11440, 11605, 10488, 11509, 11540),
    (5165, 217, 10534, 11493, 11659, 10537, 11565, 11592),
    (5189, 218, 10583, 11547, 11713, 10586, 11621, 11644),
    (5213, 219, 10632, 11601, 11766, 10635, 11678, 11695),
    (5237, 220, 10681, 11655, 11820, 10684, 11735, 11745),
    (5262, 221, 10732, 11710, 11878, 10735, 11780, 11812),
]

BOUNDARY_START = (6, 2, 8, 16)


def run_all():
    n_ok = 0
    # Check 1: all 221 transition pairs (442 windows) exact outer brackets + EVERY interior integer c
    bad1 = 0
    signs_checked = 0
    for m, o, kpre, pl, pr, kres, rl, rr in TRANSITIONS:
        # pre-jump (m - 1, kpre)
        if alt_diff_sign(m - 1, kpre, pl - 1) <= 0:
            bad1 += 1
        if alt_diff_sign(m - 1, kpre, pr + 1) <= 0:
            bad1 += 1
        signs_checked += 2
        for c in range(pl, pr + 1):
            if alt_diff_sign(m - 1, kpre, c) > 0:
                bad1 += 1
            signs_checked += 1
        # reset (m, kres)
        if alt_diff_sign(m, kres, rl - 1) <= 0:
            bad1 += 1
        if alt_diff_sign(m, kres, rr + 1) <= 0:
            bad1 += 1
        signs_checked += 2
        for c in range(rl, rr + 1):
            if alt_diff_sign(m, kres, c) > 0:
                bad1 += 1
            signs_checked += 1
    if bad1 == 0 and len(TRANSITIONS) == 221:
        print(f"[PASS] Thm1_221_transition_windows_exhaustive (pairs={len(TRANSITIONS)}, windows=442, signs={signs_checked}, bad=0)")
        n_ok += 1
    else:
        print(f"[FAIL] Thm1_221_transition_windows_exhaustive (pairs={len(TRANSITIONS)}, signs={signs_checked}, bad={bad1})")

    # Check 2: sampled next-gap clearance + exhaustive start boundary m = 6
    bad2 = 0
    for m, o, kpre, pl, pr, kres, rl, rr in TRANSITIONS:
        for mm, kk, lo, hi in ((m - 1, kpre + 1, pl, pr), (m, kres + 1, rl, rr)):
            pts = (max(kk + 3, lo), (lo + hi) // 2, hi)
            for c in pts:
                if c >= kk + 2 and alt_diff_sign(mm, kk, c) <= 0:
                    bad2 += 1
    # Exhaustive start boundary m = 6, k = 2, window [8, 16]
    if alt_diff_sign(6, 2, 7) <= 0:
        bad2 += 1
    if alt_diff_sign(6, 2, 17) <= 0:
        bad2 += 1
    for c in range(8, 17):
        if alt_diff_sign(6, 2, c) > 0:
            bad2 += 1
    if alt_diff_sign(6, 3, 8) <= 0 or alt_diff_sign(6, 3, 12) <= 0 or alt_diff_sign(6, 3, 16) <= 0:
        bad2 += 1
    if bad2 == 0:
        print(f"[PASS] Thm1_next_gap_clear_and_start_boundary (jump_pairs={len(TRANSITIONS)}, boundary_m=6, bad=0)")
        n_ok += 1
    else:
        print(f"[FAIL] Thm1_next_gap_clear_and_start_boundary (jump_pairs={len(TRANSITIONS)}, boundary_m=6, bad={bad2})")

    # Check 3: linear offset formula across 222 plateaus
    bad3 = 0
    for idx, (m, o, kpre, pl, pr, kres, rl, rr) in enumerate(TRANSITIONS, start=1):
        if o != idx:
            bad3 += 1
        if kpre != 2 * (m - 1) - 10 + (o - 1):
            bad3 += 1
        if kres != 2 * m - 10 + o:
            bad3 += 1
    # Start plateau m = 6 has k = 2 = 2*6 - 10 + 0
    if 2 * 6 - 10 + 0 != 2:
        bad3 += 1
    if bad3 == 0:
        print(f"[PASS] Thm1_222_plateau_offset_formula (plateaus={len(TRANSITIONS) + 1}, bad=0)")
        n_ok += 1
    else:
        print(f"[FAIL] Thm1_222_plateau_offset_formula (plateaus={len(TRANSITIONS) + 1}, bad={bad3})")

    # Check 4: double period-121 return (42 blocks) & exact tail invariants
    ms = [r[0] for r in TRANSITIONS]
    durs = [ms[i + 1] - ms[i] for i in range(len(ms) - 1)]
    tail_durs = durs[8:]  # D_9 .. D_220
    n_plat = len(tail_durs)
    n_orders = sum(tail_durs)
    c24 = tail_durs.count(24)
    c25 = tail_durs.count(25)
    density = Fraction(n_plat, n_orders)
    mean = Fraction(n_orders, n_plat)
    slope = Fraction(2) + density
    diff121 = slope - Fraction(247, 121)
    # 42 macro-block check via D == 25 head positions
    starts = [i for i in range(len(durs)) if durs[i] == 25]
    block_lens = [ms[starts[j + 1]] - ms[starts[j]] for j in range(len(starts) - 1)]
    expected_blocks = (
        [73]
        + [97] * 3
        + [121] * 10
        + [145]
        + [121] * 5
        + [145]
        + [121] * 4
        + [145]
        + [121] * 4
        + [145]
        + [121] * 3
        + [145]
        + [121] * 4
        + [145]
        + [121] * 2
    )
    ok4 = (
        block_lens == expected_blocks
        and len(block_lens) == 42
        and n_plat == 212
        and n_orders == 5131
        and c24 == 169
        and c25 == 43
        and set(tail_durs) == {24, 25}
        and density == Fraction(212, 5131)
        and mean == Fraction(5131, 212)
        and slope == Fraction(10474, 5131)
        and diff121 == Fraction(-3, 620851)
    )
    if ok4:
        print(
            "[PASS] Thm2_double_121_return_and_tail_slope "
            "(73->97^3->121^10->145->121^5->145->121^4->145->121^4->145->121^3->145->121^4->145->121^2, "
            "orders=5131, 169x24+43x25, density=212/5131, mean=5131/212, slope=10474/5131)"
        )
        n_ok += 1
    else:
        print("[FAIL] Thm2_double_121_return_and_tail_slope")

    # Check 5: L_res=32@216, L_res=33@[205,221], L_pre(221)=169, 24 drops, 212/212 feedback
    lpre = [r[4] - r[3] + 1 for r in TRANSITIONS]
    lres = [r[7] - r[6] + 1 for r in TRANSITIONS]
    drops = [TRANSITIONS[i][1] for i in range(1, len(TRANSITIONS)) if lpre[i] < lpre[i - 1]]
    expected_drops = [85, 89, 93, 111, 114, 126, 129, 137, 140, 151, 161, 168, 171, 178, 181, 184, 188, 191, 194, 203, 206, 210, 213, 219]
    lres32 = [TRANSITIONS[i][1] for i in range(len(TRANSITIONS)) if lres[i] == 32]
    lres33 = [TRANSITIONS[i][1] for i in range(len(TRANSITIONS)) if lres[i] == 33]
    whips = [(TRANSITIONS[i][1], lres[i] - lres[i - 1]) for i in range(1, len(TRANSITIONS))]
    top5 = sorted(whips, key=lambda x: (-x[1], x[0]))[:5]
    fb = sum(1 for i in range(8, len(TRANSITIONS) - 1) if (durs[i] == 25) == (lres[i + 1] - lres[i] > 0))
    ok5 = (
        max(lres) == 33
        and lres32 == [216]
        and lres33 == [205, 221]
        and max(lpre) == 169
        and lpre[-1] == 169
        and drops == expected_drops
        and top5 == [(185, 28), (211, 26), (216, 24), (190, 23), (164, 22)]
        and fb == 212
    )
    if ok5:
        print(
            "[PASS] Thm3_Lres32_Lres33tie_Lpre169_drop24_and_212_feedback "
            "(max_Lres=33@[205,221], Lres32@[216], Lpre(221)=169, pre_drops=24, 212/212 exact)"
        )
        n_ok += 1
    else:
        print(f"[FAIL] Thm3_Lres32_Lres33tie_Lpre169_drop24_and_212_feedback (drops={len(drops)}, fb={fb}, top5={top5})")

    print(f"SUMMARY: {n_ok}/5 checks PASSED")
    if n_ok != 5:
        sys.exit(1)


def run_slice(o_lo, o_hi):
    bad = 0
    signs = 0
    for m, o, kpre, pl, pr, kres, rl, rr in TRANSITIONS:
        if not (o_lo <= o <= o_hi):
            continue
        if alt_diff_sign(m - 1, kpre, pl - 1) <= 0:
            bad += 1
        if alt_diff_sign(m - 1, kpre, pr + 1) <= 0:
            bad += 1
        signs += 2
        for c in range(pl, pr + 1):
            if alt_diff_sign(m - 1, kpre, c) > 0:
                bad += 1
            signs += 1
        if alt_diff_sign(m, kres, rl - 1) <= 0:
            bad += 1
        if alt_diff_sign(m, kres, rr + 1) <= 0:
            bad += 1
        signs += 2
        for c in range(rl, rr + 1):
            if alt_diff_sign(m, kres, c) > 0:
                bad += 1
            signs += 1
    print(f"[{'PASS' if bad == 0 else 'FAIL'}] slice_o_{o_lo}_{o_hi} (signs={signs}, bad={bad})")
    if bad != 0:
        sys.exit(1)


def run_negative():
    # Mutate last reset window upper bound 11812 -> 11813 (o = 221, m = 5262)
    m, o, kpre, pl, pr, kres, rl, rr = TRANSITIONS[-1]
    bad_rr = rr + 1
    s = alt_diff_sign(m, kres, bad_rr)
    if s > 0:
        print(f"[FAIL] negative_control_detected (o={o}, m={m}, k={kres}, c={bad_rr}, sign={s})")
        sys.exit(1)
    print(f"[UNEXPECTED PASS] negative_control_missed (o={o}, m={m}, k={kres}, c={bad_rr}, sign={s})")
    sys.exit(0)


def _usage():
    sys.stderr.write(
        "Usage:\n"
        "  python3 -I verify_h169.py\n"
        "  python3 -I verify_h169.py --o-range <lo> <hi>\n"
        "  python3 -I verify_h169.py --negative\n"
    )
    sys.exit(2)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_all()
    elif len(sys.argv) == 2 and sys.argv[1] == "--negative":
        run_negative()
    elif len(sys.argv) == 4 and sys.argv[1] == "--o-range":
        try:
            lo = int(sys.argv[2])
            hi = int(sys.argv[3])
        except ValueError:
            _usage()
        run_slice(lo, hi)
    else:
        _usage()
