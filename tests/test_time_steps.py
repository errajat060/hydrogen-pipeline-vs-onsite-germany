"""The three-hour results of the paper stay close to one-hour steps."""
from pathlib import Path; import pandas as pd
R = Path(__file__).resolve().parent.parent/'results'
def test_time_steps():
    c = pd.read_csv(R/'python_cases.csv').set_index('case').lcoh
    for f, k in (('fee', 'network_fee'), ('onsite', 'onsite')):
        s = pd.read_csv(R/f'time_steps_{f}.csv').set_index('step_hours').lcoh
        assert abs(s[3] - c[k]) < 1e-3 and 0 <= s[1] - s[3] < .05 and s.is_monotonic_increasing == (s.index[0] > s.index[-1])
