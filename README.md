# Prime proposal · Final report

[**Open the PDF report**](FINALREPORT.pdf) · [Report source](report/report.md) · [Source inventories](SOURCES.md)

This repository consolidates the mathematical solutions and measured results for Ali Najib’s *Architectural Designs for Omni-Intelligence*. It includes the original simulation reruns, the single-camera and coordinated two-camera studies, graph results under full and partial observations, and a new benchmark for choosing a field representation from live readings.

- The single-camera planner improved mean return over its strongest stationary control by **0.0690 in 2D**. The corresponding 3D interval included zero.
- Two-camera coordination lowered nominal 2D loss by **39.7%** compared with independent choices using the same shared observer. The nominal 3D comparison was inconclusive.
- With an episode’s field family hidden, the new mixture lowered joint-policy loss on the calibrated shift from **0.06156 to 0.00431 in 2D** and from **0.04916 to 0.000719 in 3D**, compared with keeping the nominal model fixed. Errors remained high on a wave mode absent from both models.
- The finite graph results give equilibrium and gradient formulas for contractive networks and a rank condition for identifying supported weights in partially observed linear networks.

The finite results apply under documented assumptions. The general Omni-Intelligence objective and the proposal’s open mathematical conjectures remain unresolved.

## Results and derivations

| Material | Location |
| --- | --- |
| Original simulator and single-camera results | [Summary](results/summary.json), [episodes](results/active-episodes.csv), [original reruns](results/upstream) |
| Cyclic equilibrium, derivatives, and route selection | [Numerical checks](results/equilibrium.json), [StarSystem routes](results/routing.json), [derivations](BASELINE.md) |
| Coordinated sensing, supervised transfer, and partial graph recovery | [Summary](results/team/summary.json), [episodes](results/team/episodes.csv), [identification](results/team/identification.json), [derivations](COORDINATION.md) |
| Online model selection | [Summary](results/adaptation/summary.json), [episodes](results/adaptation/episodes.csv) |
| Published website comparison | [Published values and reruns](results/website-comparison.csv) |

## Reproduce

The recorded experiments used Python 3.12.14, NumPy 2.3.5 and PyTorch 2.15.0+cpu on Linux. The figure scripts additionally use Matplotlib. The PDF build uses Pandoc and XeLaTeX with DejaVu Serif, DejaVu Sans, DejaVu Sans Mono, and Latin Modern Math.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install 'numpy==2.3.5' 'matplotlib==3.10.8'
python -m pip install 'torch==2.15.0+cpu' --index-url https://download.pytorch.org/whl/cpu
python -m pip install -e .
OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -v
OPENBLAS_NUM_THREADS=1 prime-solution --output reproduced-baseline
OPENBLAS_NUM_THREADS=1 prime-team --output reproduced-team
OPENBLAS_NUM_THREADS=1 prime-adaptation --output reproduced-adaptation
bash report/build.sh
```

Use `prime-solution --website-html /path/to/index.html` alongside `--output` to include the website audit in a rerun. The source inventories pin all four inputs. [Source inventories](SOURCES.md)
