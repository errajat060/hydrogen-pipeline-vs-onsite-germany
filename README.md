# Pipeline or on-site electrolysis? Hydrogen for a 100 MW consumer in south-west Germany

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

<a href="https://errajat060.github.io/energy-modelling-projects/#watch-hydrogen-pipeline-vs-onsite-germany"><img src="https://errajat060.github.io/energy-modelling-projects/scenes/hydrogen-pipeline-vs-onsite-germany.svg" width="560" alt="Moving drawing. Route one: make hydrogen in the north-east and send it by pipeline. Route two: make it next to the user. That needs a lot of storage. With wind and solar power only: 5.49 by pipeline, 9.40 EUR/kg on site."></a>

**[Watch how it works in three steps](https://errajat060.github.io/energy-modelling-projects/#watch-hydrogen-pipeline-vs-onsite-germany)** · [Interactive hub with all projects and case studies](https://errajat060.github.io/energy-modelling-projects/hub/)

**Read this study on one page:** [English](https://errajat060.github.io/hydrogen-pipeline-vs-onsite-germany/) · [Deutsch](https://errajat060.github.io/hydrogen-pipeline-vs-onsite-germany/de/) · [Italiano](https://errajat060.github.io/hydrogen-pipeline-vs-onsite-germany/it/). The page can also read itself aloud.

**A real project on this topic:** [the German hydrogen core grid](https://errajat060.github.io/energy-modelling-projects/hub/#case-core-grid). It belongs to other companies. My case study has the published facts, sources and one calculation.

**Solver check:** on 31 December 2026 I solved `gams/model.gms` again with CPLEX, HiGHS, CBC, SoPlex, CONOPT and IPOPT. The optimum was the same each time. [Check report](https://github.com/errajat060/energy-modelling-projects/blob/main/CHECKS.md)

[![Tests](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![Animated page](https://img.shields.io/badge/open-animated%20page-d9730d)](https://errajat060.github.io/hydrogen-pipeline-vs-onsite-germany/)
[![Paper](https://img.shields.io/badge/paper-PDF-b31b1b)](paper/paper.pdf)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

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

An empty field means that the program was not used for this number. The [tests](tests) compare the programs after every change, and GitHub runs them on Linux and Windows.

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

It is based on the public list of topics of the Chair of Energy Economics at BTU Cottbus-Senftenberg: *Hydrogen Infrastructure in Germany: What is the Role of Electrolyzers in the Future?* ([list of topics](https://www.b-tu.de/energiewirtschaft/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Thanks to the authors this work relies on

The [paper](paper/paper.pdf) names the authors, with DOIs, whose data and ideas I use. Thank you for making them available.

## Limits

See the section *Limitations* in the paper.

## The other studies in this series

- [Mass and energy balance of a small alkaline electrolysis plant](https://github.com/errajat060/alkaline-electrolysis-plant-balance)
- [How much pressure should an AEM electrolysis stack deliver?](https://github.com/errajat060/high-pressure-aem-stack-design)
- [Which metal hydride pair compresses hydrogen best with low-grade heat?](https://github.com/errajat060/metal-hydride-compressor-screening)
- [What is a flexible electrolyzer worth on the German electricity market of 2025?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)

<!-- related -->
## Related projects

- [How much hydrogen fits through an old gas pipe?](https://github.com/errajat060/hydrogen-pipeline-repurposing)
- [Hydrogen for trains and buses in an Italian valley](https://github.com/errajat060/italy-h2-valley-rail-refueling-opt)
- [How big must a solar and hydrogen island grid be?](https://github.com/errajat060/solar-hydrogen-microgrid-sizing)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)
<!-- /related -->

## Questions and thanks

- **A question or a mistake?** [Open an issue](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write).
- **Was it useful?** A star helps other people find it. If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

Code, text and figures: [MIT](LICENSE). Data in `data/`: Bundesnetzagentur, SMARD.de, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
