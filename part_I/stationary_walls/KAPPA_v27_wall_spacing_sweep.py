"""Reproduce the stationary-wall critical spacings in KAPPA Part I v27.

Profiles are those of equation (56), with dimensional density scale
rho_*=1 and lengths measured in rho_*^(-1/2). This is a diagnostic
of prescribed stationary profiles, not a simulation of their evolution.

Requires numpy only.
"""
from __future__ import annotations
import argparse
import numpy as np


def critical_lengths(
    c: float, cf: float = 0.3, *, A: float = 0.5, D: float = 0.4,
    beta: float = 8.0, base: float = 0.25, R: float = 1.0,
    Q: float = 0.9, Ltest: float = 80.0, n: int = 200_001,
) -> tuple[float, float]:
    if not (0 <= c <= 1 and cf > 0 and Ltest > 0 and n > 100):
        raise ValueError('Require 0 <= c <= 1, cf>0, Ltest>0, n>100')
    u = np.linspace(0.0, 2.0 * np.pi, n, endpoint=False)
    wp = np.exp(-beta * (1.0 - np.cos(u)))
    wm = np.exp(-beta * (1.0 + np.cos(u)))
    dwp = -beta * np.sin(u) * wp
    dwm = beta * np.sin(u) * wm
    r = base + R * (wp + wm)
    q = Q * (wp - wm)
    dr = R * (dwp + dwm)
    dq = Q * (dwp - dwm)
    p = q / r
    dp = (dq - p * dr) / r
    dx = 2 * np.pi / Ltest
    back = -D * dx * dp
    diffusion = -A * dx * dr / r
    correction = D * dx * p * dp
    result = []
    for included in (True, False):
        maximum = 0.0
        for sign in (-1, +1):
            stress = back + sign * diffusion + (sign * correction if included else 0)
            threshold = cf * np.sqrt(r) * (1.0 - c * sign * p)
            maximum = max(maximum, float(np.max(np.abs(stress) / threshold)))
        result.append(Ltest * maximum)
    return result[0], result[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cf', type=float, default=0.3)
    parser.add_argument('--n', type=int, default=200_001)
    args = parser.parse_args()
    print(f'c_f = {args.cf:g}; sampled {args.n} points in one period')
    print('c        Lcrit(full)   Lcrit(omit tau_c)')
    for c in (0.0, 0.5, 1.0):
        full, omit = critical_lengths(c, cf=args.cf, n=args.n)
        print(f'{c:3.1f}      {full:10.4f}       {omit:10.4f}')


if __name__ == '__main__':
    main()
