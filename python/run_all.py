"""Collects the solved cases (run_cases.py first) into one table and draws the figures."""
import json
from model import *; from style import *
from run_cases import CASES
R = {k: json.load(open(HERE/f'results/case_{k}.json')) for k in CASES if (HERE/f'results/case_{k}.json').exists()}
pd.DataFrame({k: dict(lcoh=v['lcoh'], **v['caps']) for k, v in R.items()}).T.to_csv(HERE/'results/python_cases.csv', index_label='case', float_format='%.6g')
json.dump({k: dict(lcoh=v['lcoh'], caps=v['caps'], parts=v['parts']) for k, v in R.items()}, open(HERE/'results/results.json', 'w'), indent=1)
names = dict(pipeline='North-east, own pipeline', network_fee='North-east, network fee', onsite='On site', onsite_cavern='On site, if caverns existed', onsite_windN='On site, if wind were as good', grid_onsite='On site + grid power', grid_network='Free choice + grid power')
groups = [('Wind and PV', ('windN', 'pvN', 'windS', 'pvS'), GREEN), ('Grid power', ('grid',), GREY), ('Electrolyzer', ('elN', 'elS'), BLUE), ('Hydrogen storage', ('stoN', 'stoS'), ORANGE), ('Pipeline or fee', ('pipe',), RED), ('Battery', ('batpN', 'bateN', 'batpS', 'bateS'), '#b9a7d6')]
ks = [k for k in names if k in R][::-1]; fig, ax = plt.subplots(figsize=(3.5, 3.0)); left = np.zeros(len(ks))
for n, m, c in groups:
    v = np.array([sum(R[k]['parts'][a] for a in m) for k in ks]); ax.barh([names[k] for k in ks], v, left=left, color=c, label=n); left += v
for y, v in enumerate(left): ax.text(v + .1, y, f'{v:.2f}', va='center', fontsize=7)
ax.set(xlabel='Hydrogen cost, EUR per kg', xlim=(0, 11)); ax.grid(axis='y', visible=False); ax.legend(fontsize=6.5, ncol=3, loc='lower center', bbox_to_anchor=(.2, 1.0)); fig.tight_layout(); fig.savefig(HERE/'figures/fig1_costs.png')
fig, ax = plt.subplots()
for k, z, c, n in (('pipeline', 'hN', BLUE, 'Cavern in the north-east'), ('onsite', 'hS', ORANGE, 'Steel tanks on site')): d = pd.read_csv(HERE/f'results/dispatch_{k}.csv'); ax.plot(np.arange(len(d))/8, d[z]/1000, color=c, label=n)
ax.set(xlabel='Day of 2025', ylabel='Stored hydrogen, GWh (LHV)', ylim=(-1, 56)); ax.legend(); fig.tight_layout(); fig.savefig(HERE/'figures/fig2_storage.png')
print({k: round(v['lcoh'], 3) for k, v in R.items()}, {k: {a: round(b, 3) for a, b in R[k]['parts'].items() if b > .001} for k in ('pipeline', 'onsite', 'grid_onsite', 'grid_network') if k in R})
