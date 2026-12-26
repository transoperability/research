# Verification for 1.0.2 · 15 December 2026

Lean 4.35.0 checked the three auxiliary results with warnings treated as errors. Python gave identical output with and without optimization. SHA256SUMS covers every file except itself.

### verify_spider_20261204.py

    SUMMARY: spiders=28035 fails=0 cap_checks=864/864 neg_ok=True PASS

### verify_spider_checked.py

    HEAD_FIRST_32: remaining=26 capacity=25 PASS
    SUMMARY: spiders=28035 fails=0 cap_checks=864/864 neg_ok=True PASS

### verify_spider_rescue_20261213.py

    SPIDER_RESCUE_VERIFIED: n32_offhead_burned=32/32 direct_pairs=45 delayed_pairs=2319 total=2364 PASS
