# Pipeline or on-site electrolysis? Hydrogen for a 100 MW consumer in south-west Germany

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

[Read the paper (PDF)](paper/paper.pdf) · [Open the notebook](notebook.ipynb)

The question comes from the public thesis topics of the Chair of Energy Economics at BTU Cottbus-Senftenberg: *Hydrogen Infrastructure in Germany: What is the Role of Electrolyzers in the Future?* ([list of topics](https://www.b-tu.de/energiewirtschaft/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Results

- Wind and solar only: 5.49 EUR/kg from the north-east with the network fee, 9.40 EUR/kg on site
- Cheap cavern storage is the largest single reason: caverns on site would cut the cost to 6.30 EUR/kg
- With grid power the gap shrinks to 0.55 EUR/kg

![Main result](figures/fig1_costs.png)

## The same model in three programs

| Program | File | Job |
|---|---|---|
| Python (NumPy, SciPy with HiGHS, pandas) | [python/model.py](python/model.py) | main model, all figures |
| MATLAB R2026b | [matlab/model.m](matlab/model.m) | independent calculation, own figure |
| GAMS 55 | [gams/model.gms](gams/model.gms) | optimization |
| Jupyter | [notebook.ipynb](notebook.ipynb) | short guided tour |

The tests compare the results of all three programs.

## Run it

```bash
pip install -r requirements.txt
python python/run_cases.py    # about ten minutes
python python/run_all.py
python -m pytest tests
```

In MATLAB run `matlab/model.m`. In GAMS open the folder `gams` and run `model.gms`; the free demo licence is enough.

## Work from BTU Cottbus-Senftenberg that this study builds on or relates to

- L. Genge, M. Neuwirth, K. Al-Dabbas, T. Fleiter, and F. Müsgens, "Optimising green value chains for the chemical industry in Europe," *International Journal of Hydrogen Energy*, vol. 199, Art. no. 152689, 2026, doi: 10.1016/j.ijhydene.2025.152689. https://doi.org/10.1016/j.ijhydene.2025.152689
- L. Genge and F. Müsgens, "Green ammonia: A techno-economic supply chain optimization," *Journal of Cleaner Production*, vol. 566, Art. no. 148592, 2026, doi: 10.1016/j.jclepro.2026.148592. https://doi.org/10.1016/j.jclepro.2026.148592
- M. Bernecker, S. Sgarciu, X. Kan, M. Anvari, I. Riepin, and F. Müsgens, "Adaptive robust optimization for European electricity system planning considering regional Dunkelflaute events," *Applied Energy*, vol. 412, Art. no. 127671, 2026, doi: 10.1016/j.apenergy.2026.127671. https://doi.org/10.1016/j.apenergy.2026.127671
- W. Antweiler and F. Muesgens, "The new merit order: The viability of energy-only electricity markets with only intermittent renewable energy sources and grid-scale storage," *Energy Economics*, vol. 145, Art. no. 108439, 2025, doi: 10.1016/j.eneco.2025.108439. https://doi.org/10.1016/j.eneco.2025.108439

## Other sources

- BTU Cottbus-Senftenberg, Chair of Energy Economics. Hydrogen Infrastructure in Germany: What is the Role of Electrolyzers in the Future? Topic description. https://www-docs.b-tu.de/fg-energiewirtschaft/public/Abschlussarbeiten/Ausschreibung_DE_Elektrolyseure_EN_final.pdf
- BTU Cottbus-Senftenberg, Chair of Energy Economics (2026). Topics for theses, page dated 12.10.2026. https://www.b-tu.de/energiewirtschaft/lehre/abschlussarbeiten
- F. Neumann, E. Zeyen, M. Victoria, and T. Brown, "The potential role of a hydrogen network in Europe," *Joule*, vol. 7, pp. 1793–1817, 2023, doi: 10.1016/j.joule.2023.06.016. https://doi.org/10.1016/j.joule.2023.06.016
- P. Kühl, C. Nenoff, L. Weber, J. Höflinger, and S. Rönsch, "GIS-based multi-criteria site analysis of electrolyzer systems for the production of green hydrogen in Germany," *International Journal of Hydrogen Energy*, vol. 229, Art. no. 154470, 2026, doi: 10.1016/j.ijhydene.2026.154470. https://doi.org/10.1016/j.ijhydene.2026.154470
- M.-K. Senk, H. Jorschick, M. Schmid, M. Apitzsch-Delavault, and M. Schmidt, "Projected levelized cost of hydrogen for on-site supply technologies in Germany," *International Journal of Hydrogen Energy*, vol. 256, Art. no. 156089, 2026, doi: 10.1016/j.ijhydene.2026.156089. https://doi.org/10.1016/j.ijhydene.2026.156089
- Bundesnetzagentur, SMARD.de. Electricity market data 2025, licence CC BY 4.0. Downloaded 27.12.2026. https://www.smard.de
- PyPSA technology-data. Compilation of techno-economic assumptions, file costs_2030.csv; original sources (mainly the Danish Energy Agency) are named per value. Accessed 27.12.2026. https://github.com/PyPSA/technology-data
- Bundesnetzagentur (14.07.2025). Bundesnetzagentur legt Hochlaufentgelt für das Wasserstoff-Kernnetz fest. Press release. https://www.bundesnetzagentur.de/1065986
- Kost, C. et al. (2024). Stromgestehungskosten Erneuerbare Energien. Fraunhofer ISE. https://www.ise.fraunhofer.de/content/dam/ise/de/documents/publications/studies/DE2024_ISE_Studie_Stromgestehungskosten_Erneuerbare_Energien.pdf

## Limits

See the section *Limitations* in the paper. Assumed inputs are marked as assumed in its tables.

## Licence

Code, text and figures: [MIT](LICENSE). Data in `data/`: Bundesnetzagentur, SMARD.de, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
