# Pipeline or on-site electrolysis? Hydrogen for a 100 MW consumer in south-west Germany

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![Animated page](https://img.shields.io/badge/open-animated%20page-d9730d)](https://errajat060.github.io/hydrogen-pipeline-vs-onsite-germany/)
[![Cite this work](https://img.shields.io/badge/cite-CITATION.cff-blue)](CITATION.cff)
[![Paper](https://img.shields.io/badge/paper-PDF-b31b1b)](paper/paper.pdf)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://img.shields.io/badge/portfolio-12%20projects-1f5fa8)](https://github.com/errajat060/energy-modelling-projects)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](python)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](python)
[![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](python)
[![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)](python)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c)](python)
[![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](matlab)
[![GAMS](https://img.shields.io/badge/GAMS-1f4e79)](gams)
[![Solver: HiGHS](https://img.shields.io/badge/solver-HiGHS-2e7d32)](python/model.py)
[![Solver: CPLEX](https://img.shields.io/badge/solver-CPLEX-052FAD)](gams)
[![Excel](https://img.shields.io/badge/Excel-217346)](results/calculator.xlsx)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)](notebook.ipynb)

**Run it in your browser and move the sliders:**
[![Launch on Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/errajat060/hydrogen-pipeline-vs-onsite-germany/main?urlpath=lab/tree/notebook.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/errajat060/hydrogen-pipeline-vs-onsite-germany/blob/main/notebook.ipynb)

Binder needs no account; the first start can take a few minutes. Colab needs a Google account.

[Read the paper (PDF)](paper/paper.pdf) · [Open the notebook](notebook.ipynb) · [Excel calculator](results/calculator.xlsx) · [All results in Excel](results/all_results.xlsx) · [Setup guide](SETUP.md) · [Lesson](LESSON.md) · [Slides on all five studies](https://github.com/errajat060/electrolyzer-day-ahead-market-2025/raw/main/docs/overview.pptx)

![Animation of the main result](figures/animation.gif)

## New to the topic? Start here

A factory in south-west Germany needs hydrogen all year. It can make the hydrogen next door, where there is less wind, or have it made in the windy north-east and sent through a pipeline. This study lets a computer build both systems for the real weather of 2025 and compares the bill.

**[Open the animated page](https://errajat060.github.io/hydrogen-pipeline-vs-onsite-germany/)**: charts, sliders and a 3D view in the browser, no installation.

**Guess first:** What makes hydrogen from next door so expensive: weaker wind, or something else?

<details>
<summary>Show the answer</summary>

Mostly storage. Steel tanks for the calm weeks cost far more than salt caverns, which the model has only in the north-east. With caverns on site the cost would fall from 9.40 to 6.30 EUR/kg.

</details>

Want to understand the calculation? The [lesson](LESSON.md) builds it up step by step.

## Results

- Wind and solar only: 5.49 EUR/kg from the north-east with the network fee, 9.40 EUR/kg on site
- Cheap cavern storage is the largest single reason: caverns on site would cut the cost to 6.30 EUR/kg
- With grid power the gap shrinks to 0.55 EUR/kg
- One-hour instead of three-hour steps change the first two results by less than 0.04 EUR/kg

![Main result](figures/fig1_costs.png)

## One question, several programs

| Program | File | Job |
|---|---|---|
| Python (NumPy, SciPy, pandas) | [python/model.py](python/model.py) | main model |
| Python (Matplotlib) | [python/run_all.py](python/run_all.py), [python/animate.py](python/animate.py) | figures and animation |
| MATLAB R2026b | [matlab/model.m](matlab/model.m) | independent calculation |
| MATLAB R2026b | [matlab/explore.m](matlab/explore.m) | the whole model in MATLAB, solved with my own LP solver [lp_ipm.m](matlab/lp_ipm.m) |
| GAMS 55 | [gams/model.gms](gams/model.gms) | optimization |
| GAMS 55 | [gams/explore.gms](gams/explore.gms) | five pipeline prices as linear programs |
| Excel | [results/calculator.xlsx](results/calculator.xlsx) | change an input, see the result, no code needed |
| Python and JavaScript (Plotly) | [python/reading_page.py](python/reading_page.py), [open the page](https://errajat060.github.io/hydrogen-pipeline-vs-onsite-germany/) | animated reading page with sliders |
| Excel | [results/all_results.xlsx](results/all_results.xlsx) | all result tables in one file |
| VS Code | [.vscode/tasks.json](.vscode/tasks.json) | **Terminal > Run Task** starts Python, GAMS, MATLAB or the comparison |
| Jupyter | [notebook.ipynb](notebook.ipynb) | short guided tour |
| Input values | [INPUTS.md](INPUTS.md) | every input with its source |
| Run logs | [logs](logs) | what Python, GAMS and MATLAB printed in the last run |
| Lesson | [LESSON.md](LESSON.md) | the idea explained step by step, with code and an exercise |
| LaTeX | [paper/paper.tex](paper/paper.tex) | paper |

### Same question, same answer

| Result | Python | MATLAB | GAMS | Excel |
|---|---|---|---|---|
| Pipeline plan, five-day steps, EUR/kg | 4.6393 | 4.6393 | 4.6393 |  |
| On-site plan, five-day steps, EUR/kg | 8.4898 | 8.4898 | 8.4898 |  |
| Pipeline plan, three-hour steps, EUR/kg | 5.34 | 5.34 |  | 5.34 |

An empty field means that the program was not used for this number. The [tests](tests) compare the programs after every change, GitHub runs them on Linux and Windows, and I ran them on a Mac.

## Knowledge used in this project

**Engineering and economics:** energy system modelling, investment planning, linear programming, numerical methods, power market and weather data, hydrogen infrastructure.

**Software:** Python, NumPy, SciPy, pandas, Matplotlib, Jupyter, MATLAB, GAMS, Excel, LaTeX, Git and GitHub Actions.

## Data

The CSV and JSON files in `results/` were produced by the programs in this repository and may be reused under the MIT licence. Input values taken from other people are cited where they are used; my own assumptions are marked as assumed in the tables of the paper.

## Run it

```bash
pip install -r requirements.txt
python python/run_cases.py    # about ten minutes
python python/time_steps.py fee       # test of the time step, about three minutes
python python/time_steps.py onsite
python python/run_all.py
python python/animate.py
python python/reading_page.py
python -m pytest tests
```

In MATLAB run `matlab/model.m` and `matlab/explore.m`; no toolbox is needed. In GAMS open the folder `gams` and run the two `.gms` files; the free demo licence is enough. New to these programs? The [setup guide](SETUP.md) explains every step.

## Where the question comes from

It is based on the public thesis topics of the Chair of Energy Economics at BTU Cottbus-Senftenberg: *Hydrogen Infrastructure in Germany: What is the Role of Electrolyzers in the Future?* ([list of topics](https://www.b-tu.de/energiewirtschaft/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Thanks to the authors this work relies on

### BTU Cottbus-Senftenberg

- L. Genge, M. Neuwirth, K. Al-Dabbas, T. Fleiter, and F. Müsgens, "Optimising green value chains for the chemical industry in Europe," *International Journal of Hydrogen Energy*, vol. 199, Art. no. 152689, 2026, doi: 10.1016/j.ijhydene.2025.152689. https://doi.org/10.1016/j.ijhydene.2025.152689
- L. Genge and F. Müsgens, "Green ammonia: A techno-economic supply chain optimization," *Journal of Cleaner Production*, vol. 566, Art. no. 148592, 2026, doi: 10.1016/j.jclepro.2026.148592. https://doi.org/10.1016/j.jclepro.2026.148592
- M. Bernecker, S. Sgarciu, X. Kan, M. Anvari, I. Riepin, and F. Müsgens, "Adaptive robust optimization for European electricity system planning considering regional Dunkelflaute events," *Applied Energy*, vol. 412, Art. no. 127671, 2026, doi: 10.1016/j.apenergy.2026.127671. https://doi.org/10.1016/j.apenergy.2026.127671
- W. Antweiler and F. Muesgens, "The new merit order: The viability of energy-only electricity markets with only intermittent renewable energy sources and grid-scale storage," *Energy Economics*, vol. 145, Art. no. 108439, 2025, doi: 10.1016/j.eneco.2025.108439. https://doi.org/10.1016/j.eneco.2025.108439

### Other sources

- BTU Cottbus-Senftenberg, Chair of Energy Economics. Hydrogen Infrastructure in Germany: What is the Role of Electrolyzers in the Future? Topic description. https://www-docs.b-tu.de/fg-energiewirtschaft/public/Abschlussarbeiten/Ausschreibung_DE_Elektrolyseure_EN_final.pdf
- BTU Cottbus-Senftenberg, Chair of Energy Economics (2026). Topics for theses, page dated 12.10.2026. https://www.b-tu.de/energiewirtschaft/lehre/abschlussarbeiten
- F. Neumann, E. Zeyen, M. Victoria, and T. Brown, "The potential role of a hydrogen network in Europe," *Joule*, vol. 7, pp. 1793–1817, 2023, doi: 10.1016/j.joule.2023.06.016. https://doi.org/10.1016/j.joule.2023.06.016
- P. Kühl, C. Nenoff, L. Weber, J. Höflinger, and S. Rönsch, "GIS-based multi-criteria site analysis of electrolyzer systems for the production of green hydrogen in Germany," *International Journal of Hydrogen Energy*, vol. 229, Art. no. 154470, 2026, doi: 10.1016/j.ijhydene.2026.154470. https://doi.org/10.1016/j.ijhydene.2026.154470
- M.-K. Senk, H. Jorschick, M. Schmid, M. Apitzsch-Delavault, and M. Schmidt, "Projected levelized cost of hydrogen for on-site supply technologies in Germany," *International Journal of Hydrogen Energy*, vol. 256, Art. no. 156089, 2026, doi: 10.1016/j.ijhydene.2026.156089. https://doi.org/10.1016/j.ijhydene.2026.156089
- Bundesnetzagentur, SMARD.de. Electricity market data 2025, licence CC BY 4.0. Downloaded 27.12.2026. https://www.smard.de
- PyPSA technology-data. Compilation of techno-economic assumptions, file costs_2030.csv; original sources (mainly the Danish Energy Agency) are named per value. Accessed 27.12.2026. https://github.com/PyPSA/technology-data
- Bundesnetzagentur (14.07.2025). Bundesnetzagentur legt Hochlaufentgelt für das Wasserstoff-Kernnetz fest. Press release. https://www.bundesnetzagentur.de/1065986
- OGE, "Hochlaufentgelt für das Wasserstoff-Kernnetz," 20.01.2026. https://oge.net/_Resources/Persistent/5/b/c/e/5bce91847ba36805d3d39c2b3652a51909eb4400/20260120_OGE_Hochlaufentgelt_Wasserstoff-Kernnetz_DE_final.pdf
- ONTRAS Gastransport, "Hochlaufentgelt für das Wasserstoff-Kernnetz," fee for 2027. Accessed 27.12.2026. https://ontras.com/de/media/2230/download?attachment=
- C. Kost et al., "Stromgestehungskosten Erneuerbare Energien," Fraunhofer ISE, 2024. https://www.ise.fraunhofer.de/content/dam/ise/de/documents/publications/studies/DE2024_ISE_Studie_Stromgestehungskosten_Erneuerbare_Energien.pdf
- S. Mehrotra, "On the Implementation of a Primal-Dual Interior Point Method," *SIAM Journal on Optimization*, vol. 2, pp. 575–601, 1992, doi: 10.1137/0802028. https://doi.org/10.1137/0802028

## Limits

See the section *Limitations* in the paper.

## The other studies in this series

- [Mass and energy balance of a small alkaline electrolysis plant](https://github.com/errajat060/alkaline-electrolysis-plant-balance)
- [How much pressure should an AEM electrolysis stack deliver?](https://github.com/errajat060/high-pressure-aem-stack-design)
- [Which metal hydride pair compresses hydrogen best with low-grade heat?](https://github.com/errajat060/metal-hydride-compressor-screening)
- [What is a flexible electrolyzer worth on the German electricity market of 2025?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)

## Licence

Code, text and figures: [MIT](LICENSE). Data in `data/`: Bundesnetzagentur, SMARD.de, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
