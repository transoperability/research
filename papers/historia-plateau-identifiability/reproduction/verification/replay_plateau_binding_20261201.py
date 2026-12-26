"""Bind the published benchmark literals and replay to the stored data."""
import json
import platform
import re
import runpy
from fractions import Fraction
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLATEAUS = {
    'thera': ('Thera_1620_1540_BC', 80, 3530),
    'hallstatt': ('Hallstatt_800_400_BC', 400, 2550),
    'hallstattCore': ('Hallstatt_Core_FlatShelf', 150, 2480),
}
RATIOS = {'half': Fraction(1, 2), 'one': Fraction(1), 'two': Fraction(2)}
N = (3, 5, 10, 20)
FIELDS = ('free_order_t1_median_spread', 'free_order_mid_median_spread', 'known_span_median_spread')


def require(condition, witness):
    if not condition:
        raise ValueError(witness)


def cells(table, expected):
    require(table['total_cells'] == 36 and table['runs_per_cell'] == 20, 'design size')
    keyed = {(r['plateau'], r['W'], Fraction(str(r['L_over_W'])), r['n'], r['L']):
             tuple(Fraction(str(r[f])) for f in FIELDS) for r in table['cells']}
    require(len(table['cells']) == len(keyed) == 36 and keyed.keys() == expected, 'design keys')
    return keyed


def paired(table):
    rows = table['explicit_witness_pairs']
    by_shift = {row['shift_yr']: row for row in rows}
    require(len(rows) == 2 and by_shift.keys() == {20, -60}, 'witness shifts')
    return by_shift


def literals(path, medians, pairs):
    source = path.read_text()
    token = r'⟨\.(\w+), (\d+), \.(\w+), (\d+), (\d+), (\d+), (\d+), (\d+)⟩'
    rows = re.findall(token, source.split('def plateaus', 1)[0])
    table = {(PLATEAUS[p][0], int(w), RATIOS[r], int(n), int(span)):
             tuple(Fraction(int(value), 2) for value in (a, b, c))
             for p, w, r, span, n, a, b, c in rows}
    require(len(rows) == len(table) == 36 and table == medians, 'Lean benchmark literals')
    for case, shift in (('theraWitness', 20), ('hallstattWitness', -60)):
        body = source.split(f'def {case} : WitnessPair :=', 1)[1].split('}', 1)[0]
        row = pairs[shift]
        for lean_name, json_name in (('thetaA', 'theta_A_cal_BP'), ('thetaB', 'theta_B_cal_BP'),
                                     ('observations', 'y_14C_BP')):
            match = re.search(rf'{lean_name} := \[([0-9, ]+)\]', body)
            require(match is not None and tuple(map(int, match[1].split(','))) == tuple(row[json_name]),
                    (case, lean_name))
        for lean_name, json_name in (('chi2AMillionths', 'chi2_A'), ('chi2BMillionths', 'chi2_B')):
            match = re.search(rf'{lean_name} := (\d+)', body)
            require(match is not None and int(match[1]) == 10**6 * Fraction(str(row[json_name])),
                    (case, lean_name))
        for field, value in (('shiftYr', shift), ('sigma', row['sigma_meas']), ('epsilon', row['eps'])):
            match = re.search(rf'{field} := (-?\d+)', body)
            require(match is not None and int(match[1]) == value, (case, field))


def main():
    saved = json.loads((ROOT / 'witnesses/historia_plateau_witnesses.json').read_text())
    program = runpy.run_path(str(ROOT / 'verification/verify_historia_plateau_v1.py'))
    np = program['np']
    planned = set()
    for (plateau, width, center), ratio, n in product(PLATEAUS.values(), RATIOS.values(), N):
        nominal = int(ratio * width)
        dates = [round(center - Fraction(nominal, 2) + Fraction(i * nominal, n - 1)) for i in range(n)]
        require(list(np.round(np.linspace(center - nominal / 2, center + nominal / 2, n))) == dates,
                (plateau, ratio, n, 'grid rounding'))
        require(dates[-1] - dates[0] == (76 if width == 150 and ratio == Fraction(1, 2) else nominal),
                (plateau, ratio, n, 'actual span'))
        planned.add((plateau, width, ratio, n, nominal))
    replay = program['run_benchmark'](*program['load_intcal20'](ROOT))
    medians = cells(saved, planned)
    require(medians == cells(replay, planned), 'numerical medians')
    witnesses = paired(saved)
    for shift, rec in paired(replay).items():
        row = witnesses[shift]
        for field in ('theta_A_cal_BP', 'theta_B_cal_BP', 'y_14C_BP', 'chi2_A', 'chi2_B'):
            require(rec[field] == row[field], (shift, field))
    literals(ROOT / 'verification/PlateauBenchmarkLiterals.lean', medians, witnesses)
    print(f'PLATEAU_BINDING_PASS: 36 planned cells, 108 replayed medians, two shifted pairs and Lean literals')
    print(f'{platform.python_implementation()} {platform.python_version()} | NumPy {np.__version__} | {platform.system()} {platform.machine()}')


if __name__ == '__main__':
    main()
