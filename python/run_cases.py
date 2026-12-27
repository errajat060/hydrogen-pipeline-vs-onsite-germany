"""Solve one or more cases and store the results. Usage: python run_cases.py pipeline onsite ..."""
import json, sys, time
from model import *

FEE = 2*25.0*1000*HHV_LHV                  # entry + exit, 25 EUR/kWh/h/a (Bundesnetzagentur, 14.07.2025), EUR/MW LHV/a
windy = dict(P, wind_flh=(3000.0, 3000.0), pv_flh=(1000.0, 1000.0))
CASES = {
    'pipeline':        dict(pipeline='own'),
    'network_fee':     dict(pipeline=FEE),
    'onsite':          dict(pipeline=None),
    'onsite_windN':    dict(pipeline=None, same=True),
    'onsite_cavern':   dict(pipeline=None, storage=('cavern', 'cavern')),
    'pipeline_tank':   dict(pipeline='own', storage=('tank', 'tank')),
    'grid_onsite':     dict(pipeline=None, grid=True),
    'grid_network':    dict(pipeline=FEE, grid=True),
    'onsite_cheap_el': dict(pipeline=None, cost_scale=dict(el=0.5833)),
    'fee_cheap_el':    dict(pipeline=FEE, cost_scale=dict(el=0.5833)),
}
if __name__ == '__main__':
    hourly = pd.read_csv(HERE/'data/smard_2025_hourly.csv').price_eur_mwh.values
    for name in (sys.argv[1:] or CASES):
        k = dict(CASES[name]); t = time.time(); pr = profiles()
        if k.pop('same', False): pr = (pr[0], pr[1], pr[0], pr[1])
        q, dt = small(pr, 2920)
        if k.pop('grid', False): k['grid'] = np.maximum(hourly, 0).reshape(2920, 3).mean(1)   # prices below zero count as zero, otherwise wasting power would pay
        r = solve(q, dt, solver='highs-ipm', **k)
        ops = r.pop('ops'); r['seconds'] = round(time.time() - t, 1)
        if name in ('pipeline', 'onsite'):
            ops.assign(wN=q[0], sN=q[1], wS=q[2], sS=q[3]).to_csv(HERE/f'results/dispatch_{name}.csv', index=False, float_format='%.6g')
        json.dump(r, open(HERE/f'results/case_{name}.json', 'w'), indent=1); print(name, round(r['lcoh'], 3), {a: round(b) for a, b in r['caps'].items() if b > .5}, r['seconds'], flush=True)
