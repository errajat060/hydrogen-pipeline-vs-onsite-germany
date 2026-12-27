"""Does the length of a time step change the answer? The paper uses three hours.

Each case uses one region only (north-east with network fee, or on site with tanks), as in the optimal plans of the paper.
Costs are scaled for the solver. Usage: python time_steps.py fee | onsite [hours ...]
"""
import sys, time
import model
from model import *
from run_cases import FEE
plain = model.linprog; SCALE = 1e4
def one_region(case):
    off = 'S' if case == 'fee' else 'N'
    def f(c, A_ub, b_ub, A_eq, b_eq, bnd, method):
        n = (len(c) - len(CAPS))//len(OPS); bnd = list(bnd)
        for j, o in enumerate(OPS):                                       # the unused region gets no plant and no store
            if o in ('e'+off, 'ch'+off, 'dis'+off, 'soc'+off, 'grid'+off) or (o == 'h'+off): bnd[j*n:j*n + n] = [(0, 0)]*n
        for j, k in enumerate(CAPS):
            if k.endswith(off): bnd[len(OPS)*n + j] = (0, 0)
        s = plain(c/SCALE, A_ub, b_ub, A_eq, b_eq, bnd, method=method); s.fun = None if s.fun is None else s.fun*SCALE; return s
    return f
if __name__ == '__main__':
    case = sys.argv[1]; model.linprog = one_region(case); pr = profiles(); rows = []
    for hours in [int(h) for h in sys.argv[2:]] or (120, 24, 12, 6, 3, 2, 1):
        q, dt = small(pr, 8760//hours); t = time.time()
        r = solve(q, dt, pipeline=FEE if case == 'fee' else None, solver='highs-ipm')
        rows.append(dict(step_hours=hours, lcoh=r['lcoh'], **{k: v for k, v in r['caps'].items() if v > .5}))
        pd.DataFrame(rows).to_csv(HERE/f'results/time_steps_{case}.csv', index=False, float_format='%.5g')
        print(f"{case} {hours:4d} h  {r['lcoh']:.4f} EUR/kg  {time.time() - t:.0f} s", flush=True)
