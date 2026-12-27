import sys; from pathlib import Path; H = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(H/'python'))
import numpy as np, pandas as pd; from model import *
def test_gams():
    g = pd.read_csv(H/'results/gams_small.csv').set_index('case').lcoh_EUR_kg; q, dt = small(profiles())
    assert np.isclose(solve(q, dt)['lcoh'], g.pipeline, atol=1e-5) and np.isclose(solve(q, dt, pipeline=None)['lcoh'], g.onsite, atol=1e-5)
def test_matlab():
    m = pd.read_csv(H/'results/matlab_check.csv'); assert np.allclose(m.lcoh_matlab, m.lcoh_python, rtol=1e-5)
    assert (m.h2_balance_error_MWh < .1).all() and (m.power_excess_MW < .1).all() and (m.limit_excess < .1).all()
