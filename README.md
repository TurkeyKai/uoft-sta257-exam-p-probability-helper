# UofT STA257/261 & SOA Exam P Probability Helper

[![CI](https://github.com/TurkeyKai/uoft-sta257-exam-p-probability-helper/actions/workflows/ci.yml/badge.svg)](https://github.com/TurkeyKai/uoft-sta257-exam-p-probability-helper/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-orange.svg)](LICENSE)

Interactive Python & offline HTML study helper for **University of Toronto STA257/STA261 (Probability & Statistics)** and **SOA Exam P** by **Kai Teng**.

## Features
- **Exact Distribution Evaluators**: Binomial, Poisson, Normal CDF, Bayes Posterior updater.
- **Insurance Policy Modification Calculator**: Exact per-loss $E[Y^L]$, per-payment $E[Y^P]$, and Loss Elimination Ratio (LER) under deductibles, policy limits, and coinsurance for **Exponential** and **Pareto** losses.
- **Exam P Practice Problem Generator**: Generates randomized Exam P drills with worked solutions.
- **Offline Web Calculator**: Open `docs/index.html` directly in your browser.

## Quick Start
```bash
PYTHONPATH=src python3 -m sta257_helper --practice 3
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
