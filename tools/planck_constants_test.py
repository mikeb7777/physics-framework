"""Planck 2018 test of five mathematical constants in the CMB temperature spectrum.

Question fixed before the answer was computed: within 10 multipoles either side of l = 180 x constant,
is there more or less power than the standard cosmological model predicts?

Needs: pip install numpy scipy camb
       git clone https://github.com/heatherprince/planck-lite-py   (public Planck 2018 plik-lite data)
Run:   python3 planck_constants_test.py path/to/planck-lite-py/data/planck2018_plik_lite/
"""
import sys
import numpy as np, camb
from scipy import stats
from scipy.io import FortranFile

P = sys.argv[1].rstrip('/') + '/'
# Standard model at the Planck 2018 base parameters.
pars = camb.set_params(H0=67.36, ombh2=0.02237, omch2=0.1200, mnu=0.06, omk=0, tau=0.0544,
                       As=np.exp(3.044)*1e-10, ns=0.9649, lmax=2700, lens_potential_accuracy=1)
D = camb.get_results(pars).get_cmb_power_spectra(pars, CMB_unit='muK')['total'][:, 0]
# Planck temperature spectrum (215 bands) and its full covariance.
d = np.loadtxt(P+'cl_cmb_plik_v22.dat')
lo = np.loadtxt(P+'blmin.dat').astype(int); hi = np.loadtxt(P+'blmax.dat').astype(int); w = np.loadtxt(P+'bweight.dat')
c = FortranFile(P+'c_matrix_plik_v22.dat', 'r').read_reals(dtype=float).reshape(613, 613)
c = np.tril(c)+np.tril(c, -1).T
n, off, ls = 215, 30, np.arange(2600)
Ci = np.linalg.inv(c[:n, :n])
Cth = np.zeros(2600); Cth[2:] = D[2:2600]*2*np.pi/(ls[2:]*(ls[2:]+1))
band = lambda f: np.array([np.sum(f[off+lo[i]:off+hi[i]+1]*w[lo[i]:hi[i]+1]) for i in range(n)])
r = d[:n, 1]-band(Cth)
print(f'standard model against Planck: chi2 {r@Ci@r:.0f} for {n} bands')

def fit(l0, h=10):
    """Fractional excess within h multipoles of l0, and its error (generalized least squares)."""
    t = band(np.where(abs(ls-l0) <= h, Cth, 0)); v = 1/(t@Ci@t)
    return v*(t@Ci@r), v**.5

cs = {'sqrt3': 3**.5, 'phi': (1+5**.5)/2, 'sqrt5': 5**.5, 'e': np.e, 'pi': np.pi}
for k, x in cs.items():
    a, s = fit(180*x)
    print(f'{k:6s} l = {180*x:6.1f}  excess {100*a:+.2f}% +- {100*s:.2f}%  {a/s:+.2f} sigma')
T = np.array([band(np.where(abs(ls-180*x) <= 10, Cth, 0)) for x in cs.values()])
F = T@Ci@T.T; a = np.linalg.solve(F, T@Ci@r); q = a@F@a
print(f'all five together: chi2 {q:.2f} for 5, probability {stats.chi2.sf(q, 5):.2f}')
