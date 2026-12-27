# -*- coding: utf-8 -*-
"""Data for Sim K on visualizations.html (27 Dec 2026). The gray curve is a CAMB calculation with the Planck 2018
base parameters; the points are the Planck 2018 plik-lite temperature bands (43 groups of 215, errors from the full
covariance) and the two Planck 2018 low-ell bands. Checked: chi-squared of the curve against the 215 bands is 206.
Moving the peaks rigidly by 1 / 2 / 4 multipoles, all else fixed, raises it by 8.6 / 36 / 146.
Needs: pip install camb scipy, and a clone of github.com/heatherprince/planck-lite-py (files from the Planck Legacy Archive).
Usage: python tools/cmb_chart_data.py <path to planck-lite-py/data>   prints the JSON held as K in viz-sims.js."""
import sys, json, os
import numpy as np, camb
from scipy.io import FortranFile
B = sys.argv[1]; P = os.path.join(B, "planck2018_plik_lite", ""); L = os.path.join(B, "planck2018_low_ell", "")
pars = camb.set_params(H0=67.36, ombh2=0.02237, omch2=0.1200, mnu=0.06, omk=0, tau=0.0544, As=np.exp(3.044) * 1e-10, ns=0.9649, lmax=2700, lens_potential_accuracy=1)
D = camb.get_results(pars).get_cmb_power_spectra(pars, CMB_unit="muK")["total"][:, 0]
d = np.loadtxt(P + "cl_cmb_plik_v22.dat"); lo = np.loadtxt(P + "blmin.dat").astype(int); hi = np.loadtxt(P + "blmax.dat").astype(int); w = np.loadtxt(P + "bweight.dat")
c = FortranFile(P + "c_matrix_plik_v22.dat", "r").read_reals(dtype=float).reshape(613, 613); c = np.tril(c) + np.tril(c, -1).T
n, off, ls = 215, 30, np.arange(2600); X, C = d[:n], c[:n, :n]
Cth = np.zeros(2600); Cth[2:] = D[2:2600] * 2 * np.pi / (ls[2:] * (ls[2:] + 1))
r0 = X[:, 1] - np.array([np.sum(Cth[off + lo[i]:off + hi[i] + 1] * w[lo[i]:hi[i] + 1]) for i in range(n)])
print("chi2", r0 @ np.linalg.solve(C, r0), "for", n, "bands", file=sys.stderr)
pts, low = [], []
for g in np.array_split(np.arange(n), 43):
    f = X[g, 0] * (X[g, 0] + 1) / 2 / np.pi; W = 1 / (f * X[g, 2]) ** 2; W /= W.sum()
    pts.append([round(float(W @ X[g, 0])), round(float(W @ (f * r0[g])), 1), round(float(np.sqrt((W * f) @ C[np.ix_(g, g)] @ (W * f))), 1)])
q = np.loadtxt(L + "CTT_bin_low_ell_2018.dat"); a = np.loadtxt(L + "blmin_low_ell.dat").astype(int); b = np.loadtxt(L + "blmax_low_ell.dat").astype(int); wl = np.loadtxt(L + "bweight_low_ell.dat")
for i in range(2):
    s = np.arange(a[i], b[i] + 1); tt = np.sum(wl[s] * Cth[2 + s]); f = D[int(round(q[i, 0]))] / tt
    low.append([float(q[i, 0]), round(float(f * (q[i, 1] - tt)), 1), round(float(f * q[i, 2]), 1), int(2 + s[0]), int(2 + s[-1])])
grid = list(range(2, 31)) + list(range(35, 2501, 8)) + [2500]
print(json.dumps({"l": grid, "D": [round(float(D[l]), 1) for l in grid], "pts": pts, "low": low}, separators=(",", ":")))
