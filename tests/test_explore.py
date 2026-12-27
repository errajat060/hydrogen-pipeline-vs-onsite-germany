"""Extra study: pipeline cost. HiGHS (Python), GAMS and the MATLAB interior point code."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(H/'python'))
import numpy as np, pandas as pd; from model import *
def test_pipe_cost():
    g, m = pd.read_csv(H/'results/gams_pipe_cost.csv'), pd.read_csv(H/'results/matlab_pipe_cost.csv'); q, dt = small(profiles())
    assert np.allclose(g.lcoh, m.lcoh, atol=1e-4) and np.isclose(solve(q, dt, pipeline=None)['lcoh'], m.onsite[0], atol=1e-4)
    for r in g.itertuples(): assert np.isclose(solve(q, dt, cost_scale=dict(pipe_km=r.factor))['lcoh'], r.lcoh, atol=1e-4)
