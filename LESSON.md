# Lesson: How a computer plans an energy system

By Rajat Kumar. For readers who know school physics and a little Python. About 20 minutes.

Open a terminal in the folder `python`, start `python` and type the blocks one after the other. The outputs below come from running exactly this code.

**What you will be able to do:** read a linear investment model and find out why one plan is cheaper than another.

## 1. Turn an investment into a yearly cost

A machine is paid once and used for many years. The annuity spreads the price over its life, including interest. By hand for the electrolyzer: 1886 EUR/kW, 25 years and 7 % interest give a factor of 0.0858. With 4 % for maintenance each year the cost is 1886 x 0.1258 = 237 EUR per kW and year.

```python
from model import *

print(round(costs()['el']/1000, 1), 'EUR per kW and year')
print('cavern', round(costs()['cavern']), 'and tank', round(costs()['tank']), 'EUR per MWh and year')
```

Output:

```text
237.3 EUR per kW and year
cavern 187 and tank 1942 EUR per MWh and year
```

Look at the second line. Storing the same hydrogen costs about ten times more in steel. Keep this in mind.

## 2. Three kinds of sentences

A linear program has only three kinds of sentences:

- **Choices:** how much wind, solar, electrolyzer, storage and pipeline to build, and what to do in every time step.
- **Rules:** power used cannot exceed power made; the store today equals the store yesterday plus what came in minus what went out; nothing may exceed its size.
- **Goal:** the lowest yearly cost.

The solver finds the best plan that breaks no rule.

## 3. Solve a small version in a moment

The full model has 2920 time steps. For learning, 73 steps of five days are enough.

```python
q, dt = small(profiles())
a, b = solve(q, dt), solve(q, dt, pipeline=None)
print('with pipeline', round(a['lcoh'], 2), 'EUR/kg; on site', round(b['lcoh'], 2), 'EUR/kg')
```

Output:

```text
with pipeline 4.64 EUR/kg; on site 8.49 EUR/kg
```

These values are lower than in the paper, because five-day averages hide calm days. A model is only as good as its time steps.

## 4. Ask why

Change one thing at a time. Here the on-site plan may use a cavern, and nothing else changes.

```python
c = solve(q, dt, pipeline=None, storage=('cavern', 'cavern'))
print('on site with a cavern', round(c['lcoh'], 2), 'EUR/kg')
```

Output:

```text
on site with a cavern 5.42 EUR/kg
```

The gap closes by a large part, so storage was a main reason. This way of asking is worth more than any single number.

## Exercise

Make the electrolyzer half as expensive with `cost_scale=dict(el=0.5)`. Which plan gains more, and why?

## Continue

The full story with sources is in the [paper](paper/paper.pdf). To install the programs see the [setup guide](SETUP.md). Text and code: [MIT licence](LICENSE).
