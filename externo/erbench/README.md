---
language:
- en
size_categories:
- 1K<n<10K
---

# Equation Recovery Benchmark

This dataset contains the public regression tasks and evaluation metrics for the 
[Equation Recovery Benchmark](https://equation-discovery.ti2.fmi.uni-jena.de/).

You find the different regression tasks inside `train.csv`.
Evaluation code to score a symbolic regression algorithm is located inside `src`.
An example is provided in `src/quickstart.ipynb`.

The dataset contains the following columns
- Collection: dataset name
- task ID: unique ID
- description: some string giving a description of the expression
- dtype: type of data, used for sampling (int or float)
- expression: expression that represents the target function
- name: sometimes the expressions have special names (e.g. gompertz density)
- scientific field: area of science, where expression applies
- support: list of intervals (a,b) for each independent variable. Within the hypercube of these intervals, the expression is valid.

The following licenses apply to the datasets:

- Densities: BSD 3-Clause
- Eponymous: CC-BY-SA 4.0
- Feynman: MIT
- Keijzer: BSD 3-Clause
- Korns: BSD 3-Clause
- Koza: BSD 3-Clause
- Livermore: BSD 3-Clause
- Nguyen: BSD 3-Clause
- OEIS: CC-BY-SA 4.0
- Pagie: BSD 3-Clause
- SynEq: MIT
- SRDS: MIT
- Strogatz: GPL-3.0
- Vladislavleva: BSD 3-Clause
