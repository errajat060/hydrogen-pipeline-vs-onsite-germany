# Input values and where they come from

The values stand in [python/model.py](python/model.py). "Own assumption" means that I chose the value and no source proves it.

| Input | Value | Source |
|---|---|---|
| Onshore wind | 1383 EUR/kW, 30 years | [PyPSA technology-data, Danish Energy Agency](https://github.com/PyPSA/technology-data) |
| Solar power | 483 EUR/kW, 40 years | [PyPSA technology-data, Danish Energy Agency](https://github.com/PyPSA/technology-data) |
| Electrolyzer price | 1886 EUR/kW | [PyPSA technology-data, private communications and IEA](https://github.com/PyPSA/technology-data) |
| Electrolyzer efficiency and lifetime | 62.2 % (LHV), 25 years | [PyPSA technology-data, Danish Energy Agency](https://github.com/PyPSA/technology-data) |
| Battery | 190 EUR/kWh and 214 EUR/kW | [PyPSA technology-data, Danish Energy Agency](https://github.com/PyPSA/technology-data) |
| Salt cavern | 2.67 EUR/kWh, 100 years | [PyPSA technology-data, Danish Energy Agency](https://github.com/PyPSA/technology-data) |
| Steel tank | 17.0 EUR/kWh, 20 years | [PyPSA technology-data, based on Stöckl et al. (2021)](https://github.com/PyPSA/technology-data) |
| Pipeline | 382 EUR/(MW km) | [PyPSA technology-data, European Hydrogen Backbone (2021)](https://github.com/PyPSA/technology-data) |
| Length of the pipeline | 500 km | own assumption |
| Network fee | 25 EUR/(kWh/h) a year, for entry and for exit | [Bundesnetzagentur (2025)](https://www.bundesnetzagentur.de/1065986) |
| Newer network fee | 26.11 EUR/(kWh/h) for 2027, adds less than 0.01 EUR/kg, not used here | [ONTRAS](https://ontras.com/de/media/2230/download?attachment=) |
| Hourly wind and solar output of 2025 | control areas of 50Hertz and TransnetBW | [Bundesnetzagentur, SMARD.de, CC BY 4.0](https://www.smard.de) |
| Wind, full-load hours | 3000 north-east, 2100 south-west | own assumption |
| Solar, full-load hours | 1000 north-east, 1080 south-west | own assumption |
| Hourly power price of 2025 | for the cases with grid power | [Bundesnetzagentur, SMARD.de, CC BY 4.0](https://www.smard.de) |
| Interest rate | 7 % | own assumption |

All references of the study are in the [README](README.md#thanks-to-the-authors-this-work-relies-on) and in the [paper](paper/paper.pdf).
