"""Download hourly German market data for 2025 from SMARD (Bundesnetzagentur, CC BY 4.0)."""
import json, subprocess, time
import pandas as pd
F = {"price_eur_mwh": (4169, "DE-LU"), "wind_onshore_mwh": (4067, "DE"), "solar_mwh": (4068, "DE"), "load_mwh": (410, "DE")}
B = "https://www.smard.de/app/chart_data"
def get(u):
    for _ in range(4):
        r = subprocess.run(["curl", "-s", "-m", "25", "-A", "Mozilla/5.0", u], capture_output=True, text=True).stdout
        try: return json.loads(r)
        except ValueError: time.sleep(1)
    raise RuntimeError(u)
a, b = (pd.Timestamp(x, tz="Europe/Berlin") for x in ("2025-01-01", "2026-01-01"))
def series(f, reg):
    ts = [t for t in get(f"{B}/{f}/{reg}/index_hour.json")["timestamps"] if a.timestamp()*1e3 - 8*864e5 < t < b.timestamp()*1e3]
    rows = [p for t in ts for p in get(f"{B}/{f}/{reg}/{f}_{reg}_hour_{t}.json")["series"]]
    s = pd.Series(dict(rows)); s.index = pd.to_datetime(s.index, unit="ms", utc=True)
    return s[(s.index >= a) & (s.index < b)]
def table(spec, path):
    d = pd.DataFrame({n: series(*v) for n, v in spec.items()}); d.index.name = "time_utc"; d.to_csv(path); print(path, d.shape, d.isna().sum().sum(), d.sum().round(0).to_dict())
if __name__ == "__main__":
    import sys
    if "zones" in sys.argv:
        table({"wind_50hertz": (4067, "50Hertz"), "solar_50hertz": (4068, "50Hertz"), "wind_transnetbw": (4067, "TransnetBW"), "solar_transnetbw": (4068, "TransnetBW")}, "smard_2025_zones.csv")
    else:
        table(F, "smard_2025_hourly.csv")
