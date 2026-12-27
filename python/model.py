"""Hydrogen for a 100 MW consumer in south-west Germany: electrolysis on site or in the north-east with a pipeline.

One linear program chooses wind, PV, battery, electrolyzer, hydrogen storage and pipeline capacity together with the
hourly operation for the whole year 2025. Region N: 50Hertz control area. Region S: TransnetBW control area.
"""
from pathlib import Path
import numpy as np, pandas as pd, scipy.sparse as sp
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent.parent
RATE = 0.07                                                     # interest rate (assumed)
ann = lambda inv, fom, n, r=RATE: inv*(r/(1 - (1 + r)**-n) + fom)
HHV_LHV = 141.88/119.96
P = dict(demand=100.0, eta_el=0.6217, eta_b=0.96, km=500.0, wind_flh=(3000.0, 2100.0), pv_flh=(1000.0, 1080.0), rate=RATE)

def costs(r=RATE):
    """EUR per MW (or MWh) and year. Source: PyPSA technology-data, costs_2030.csv."""
    return dict(wind=ann(1383.3e3, .012167, 30, r), pv=ann(482.5e3, .024757, 40, r), el=ann(1886.0e3, .04, 25, r),
                bat_p=ann(213.9e3, .003375, 10, r), bat_e=ann(189.9e3, 0, 25, r), cavern=ann(2.674e3, 0, 100, r),
                tank=ann(16.974e3, .02, 20, r), pipe_km=ann(381.8331, .031667, 50, r))

def profiles(a=P):
    z = pd.read_csv(HERE/'data/smard_2025_zones.csv', index_col=0, parse_dates=True)
    f = lambda c, h: np.minimum(z[c].values/z[c].sum()*h*len(z)/8760, 1.0)
    return (f('wind_50hertz', a['wind_flh'][0]), f('solar_50hertz', a['pv_flh'][0]),
            f('wind_transnetbw', a['wind_flh'][1]), f('solar_transnetbw', a['pv_flh'][1]))

CAPS = ['windN', 'pvN', 'elN', 'batpN', 'bateN', 'stoN', 'windS', 'pvS', 'elS', 'batpS', 'bateS', 'stoS', 'pipe']
OPS = ['eN', 'chN', 'disN', 'socN', 'hN', 'eS', 'chS', 'disS', 'socS', 'hS', 'flow', 'gridN', 'gridS']

def solve(prof, dt=1.0, a=P, pipeline='own', grid=None, cost_scale={}, storage=None, solver='highs'):
    """pipeline: None, 'own' (cost per km) or a fee in EUR per MW (LHV) and year. grid: day-ahead prices for purchases (one German price zone, so the same in N and S)."""
    c = costs(a['rate']); c = {k: v*cost_scale.get(k, 1.0) for k, v in c.items()}
    n = len(prof[0]); w = 8760/(n*dt); ix = {o: j*n for j, o in enumerate(OPS)}; nc = len(OPS)*n; N = nc + len(CAPS)
    cn, cs = (storage or ('cavern', 'tank'))
    cx = np.zeros(N); fee = c['pipe_km']*a['km'] if pipeline in ('own', None) else float(pipeline)
    cx[nc:] = [c['wind'], c['pv'], c['el'], c['bat_p'], c['bat_e'], c[cn],
               c['wind'], c['pv'], c['el'], c['bat_p'], c['bat_e'], c[cs], fee]
    if grid is not None:
        for z in 'NS': cx[ix['grid'+z]:ix['grid'+z] + n] = grid*dt*w
    r = np.arange(n); prev = (r - 1) % n; e = np.ones(n); cap = {k: nc + j for j, k in enumerate(CAPS)}
    def rows(terms): return sp.csr_matrix((np.concatenate([np.broadcast_to(v, n) for _, v in terms]),
                                          (np.tile(r, len(terms)), np.concatenate([np.broadcast_to(j, n) for j, _ in terms]))), (n, N))
    V = lambda o, k=r: ix[o] + k; C = lambda o: np.full(n, cap[o])
    ub, eq, beq = [], [], []
    for z, (cw, cp) in {'N': prof[:2], 'S': prof[2:]}.items():
        ub.append(rows([(V('e'+z), 1), (V('ch'+z), 1), (V('dis'+z), -1), (C('wind'+z), -cw), (C('pv'+z), -cp)] + [(V('grid'+z), -1)]))
        ub += [rows([(V('e'+z), 1), (C('el'+z), -1)]), rows([(V('ch'+z), 1), (C('batp'+z), -1)]), rows([(V('dis'+z), 1), (C('batp'+z), -1)]),
               rows([(V('soc'+z), 1), (C('bate'+z), -1)]), rows([(V('h'+z), 1), (C('sto'+z), -1)])]
        eq.append(rows([(V('soc'+z), 1), (V('soc'+z, prev), -1), (V('ch'+z), -a['eta_b']*dt), (V('dis'+z), dt/a['eta_b'])])); beq.append(0*e)
    ub.append(rows([(V('flow'), 1), (C('pipe'), -1)]))
    eq.append(rows([(V('hN'), 1), (V('hN', prev), -1), (V('eN'), -a['eta_el']*dt), (V('flow'), dt)])); beq.append(0*e)
    eq.append(rows([(V('hS'), 1), (V('hS', prev), -1), (V('eS'), -a['eta_el']*dt), (V('flow'), -dt)])); beq.append(-a['demand']*dt*e)
    bnd = [(0, None)]*N
    if pipeline is None: bnd[cap['pipe']] = (0, 0)
    if grid is None:
        for z in 'NS': bnd[ix['grid'+z]:ix['grid'+z] + n] = [(0, 0)]*n
    s = linprog(cx, sp.vstack(ub), np.zeros(n*len(ub)), sp.vstack(eq), np.concatenate(beq), bnd, method=solver)
    assert s.status == 0, s.message
    y = s.x; h2 = a['demand']*8760; g = {k: float(y[cap[k]]) for k in CAPS}
    part = {k: float(cx[cap[k]]*y[cap[k]])/h2*33.3216/1000 for k in CAPS}
    ops = pd.DataFrame({o: y[ix[o]:ix[o] + n] for o in OPS})
    part['grid'] = sum(float((cx[ix['grid'+z]:ix['grid'+z] + n]*ops['grid'+z]).sum()) for z in 'NS')/h2*33.3216/1000
    return dict(cost=float(s.fun), lcoh=float(s.fun)/h2*33.3216/1000, caps=g, parts=part, ops=ops)

def small(prof, blocks=73):
    """Block means. 73 five-day blocks fit the GAMS demo licence (code check); 2920 three-hour blocks give the results."""
    m = len(prof[0])//blocks; return tuple(p.reshape(blocks, m).mean(1) for p in prof), float(m)
