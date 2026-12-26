# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

(Edit this section to describe your specific research project)

- **연구 주제**: 
- **핵심 contribution**: 
- **목표 venue / journal**: 
- **현재 단계**: 

## Architecture

```
project/
├── baselines/         # Models (yours + comparisons)
│   ├── <your_method>/  # Your model (trainer.py = wrapper)
│   └── <baseline_x>/   # Baselines (added via setup_baselines.sh)
├── data/              # Raw datasets (gitignore)
├── splits/            # Dataset split definitions (tracked)
├── scripts/
│   ├── benchmarks/    # Main paper entry points
│   └── studies/       # Auxiliary studies
├── analysis/          # Result CSVs + paper tables
├── results/           # Experimental outputs (gitignore)
├── manuscript/        # Paper work (folder rules: manuscript/README.md)
└── run_<task>.{py,sh} # Task entry points
```

## Development Workflow

### Setup
```bash
pip install -r requirements.txt
bash setup_baselines.sh        # If using external baseline clones
```

### Run experiment
```bash
# Python
python run_classification.py --method <name> --dataset <name> --seed 42

# Shell wrapper (recommended for batch runs)
bash run_classification.sh
```

### Analysis
- Results land in `results/`
- Aggregate to `analysis/<task>/*.csv` for paper tables
- Final paper tables: `analysis/results/`

## Conventions

- **Entry points**: `run_<task>.py` (Python logic) + `run_<task>.sh` (shell wrapper with hparams)
- **Trainer interface**: Each `baselines/<method>/trainer.py` exposes a `Trainer` class with `.fit()` / `.evaluate()` methods
- **Reproducibility**: Use fixed seeds; record git SHA in result rows
- **Result format**: CSV with columns `[method, dataset, seed, metric, value, checkpoint]`

## Notes for Claude Code

- Don't modify `splits/*.txt` files lightly — they define the official benchmark
- `results/` files can be regenerated, but `analysis/results/` are paper-bound, treat carefully
- Manuscript folder: follow `manuscript/README.md` (submission rounds, revisions, archive). Edit only `drafts/` and `figures/`; never edit a submitted round in `submission/`; move old files to `manuscript/_archive/` instead of deleting
- Long experiment runs: prefer background jobs + log files over interactive

## Memory anchors

(Add project-specific facts/decisions here as the work evolves)
