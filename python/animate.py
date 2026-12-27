"""Animation: one year of hydrogen storage, cavern in the north-east against steel tanks on site."""
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from model import *; from style import *
from pathlib import Path
H = Path(__file__).resolve().parent.parent
plt.rcParams.update({"font.size": 11, "legend.fontsize": 9, "lines.linewidth": 2})
def save(fig, draw, frames, fps=15): FuncAnimation(fig, draw, frames=frames, blit=False).save(H/"figures/animation.gif", writer=PillowWriter(fps=fps), dpi=90)
d = {k: pd.read_csv(H/f'results/dispatch_{k}.csv') for k in ('pipeline', 'onsite')}; day = np.arange(2920)/8; step = np.r_[np.arange(24, 2920, 24), np.full(15, 2919)]
w = {k: pd.Series(v).rolling(56, min_periods=1).mean().values for k, v in (('N', d['pipeline'].wN), ('S', d['onsite'].wS))}
fig, (a, b) = plt.subplots(2, 1, figsize=(9, 5), sharex=True)
def draw(f):
    k = step[f]; a.clear(); b.clear()
    a.plot(day[:k], 100*w['N'][:k], color=BLUE, lw=1.5, label='North-east'); a.plot(day[:k], 100*w['S'][:k], color=ORANGE, lw=1.5, label='South-west')
    a.set(ylim=(0, 120), ylabel='Wind output, %', title=f'Day {day[k]:.0f} of 2025 (wind: mean of the last 7 days)'); a.legend(loc='upper right', ncol=2)
    b.fill_between(day[:k], d['onsite'].hS[:k]/1e3, color=ORANGE, alpha=.35, label='Steel tanks on site'); b.plot(day[:k], d['pipeline'].hN[:k]/1e3, color=BLUE, label='Cavern in the north-east')
    b.set(xlim=(0, 365), ylim=(0, 60), xlabel='Day of 2025', ylabel='Stored hydrogen, GWh'); b.legend(loc='upper right', ncol=2); fig.tight_layout()
save(fig, draw, len(step))
