"""Independent, bounded numerical controls for the analytic gate (stdlib only).

No F1 code is imported. Numerical results are controls, not asymptotic proofs.
"""

import json
import math
from fractions import Fraction
from pathlib import Path


def log_envelope(y):
    return math.log(2) + math.exp(y / 2) * (1 + math.log(2) + y / 2)


def parameters(log_s):
    ell = math.log(log_s)
    denominator = 2 * ell - 4 * math.log(ell)
    if denominator <= 0:
        raise ValueError("asymptotic formula requires positive denominator")
    p = log_s / denominator
    y0 = 2 * (ell - math.log(ell) - math.log(8))
    if p < 1 or y0 < math.log(2):
        raise ValueError("parameters outside the stated proof regime")
    low = log_s - (p - 1) * y0
    endpoint = max(
        -(p - 1) * y0 + log_envelope(y0),
        -(p - 1) * math.log(2) + log_envelope(math.log(2)),
    )
    high = math.log(p) + endpoint
    peak = max(low, high)
    log_h = peak + math.log(math.exp(low - peak) + math.exp(high - peak))
    return {"ln_s": log_s, "p": p, "y0": y0, "log_H": log_h,
            "ratio_half_asymptotic": p / (log_s / (2 * ell))}


def ramsey_envelope_controls():
    checks = 0
    for j in range(2, 101):
        for offset in (-1, 0, 1):
            t = Fraction(1, j * j) + Fraction(offset, 10**9)
            inverse = 1 / t
            h = (inverse.numerator + inverse.denominator - 1) // inverse.denominator
            r = math.sqrt(float(inverse))
            q = math.ceil(r)
            exact = 2 * math.comb(h + q - 2, q - 1)
            assert math.log(exact) <= log_envelope(-math.log(float(t))) + 1e-10
            checks += 1
    return checks


def pair_gap_controls():
    checks = 0
    for p in (1, 2, 3, 19, 100):
        for j in range(1, 81):
            delta = Fraction(1, 2**j)
            assert 1 - (1 - delta)**p >= delta
            checks += 1
    return checks


def convexity_controls():
    checks = 0
    for p in (2, 19, 100, 10000):
        left, right = math.log(2), 30.0
        fleft = log_envelope(left) - (p - 1) * left
        fright = log_envelope(right) - (p - 1) * right
        for j in range(101):
            y = left + (right - left) * j / 100
            f = log_envelope(y) - (p - 1) * y
            assert f <= max(fleft, fright) + 1e-8
            checks += 1
    return checks


def main():
    rows = [parameters(value) for value in (1e4, 1e5, 1e6, 1e8, 1e12, 1e24, 1e48)]
    assert all(row["log_H"] < 0 for row in rows)
    result = {
        "scope": "finite numerical controls; not an acceptance PASS or an asymptotic proof",
        "ramsey_boundary_checks": ramsey_envelope_controls(),
        "exact_M_near_one_checks": pair_gap_controls(),
        "convexity_grid_checks": convexity_controls(),
        "endpoint_rows": rows,
    }
    target = Path(__file__).parent / "resultados" / "controles.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
