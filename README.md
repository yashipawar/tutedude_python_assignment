# PyFlow (Minimal Demo)

This is a minimal implementation of the Assignment 2 "PyFlow" ETL framework demo.

## Structure
- `pyflow/` - package modules (extractors, transformers, loaders, utils)
- `config/` - example config file
- `tests/` - pytest unit tests (minimal)
- `main.py` - orchestrator

## How to run
1. Ensure Python 3.8+ and dependencies installed:
   pip install -r requirements.txt
2. Create sample data files (see /mnt/data/sample_data) or update config/config.yaml paths.
3. Run:
   python main.py --config config/config.yaml

## Tests
pytest -q

