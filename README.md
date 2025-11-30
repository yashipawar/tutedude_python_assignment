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

## Walkthrough video script (short)
1. Intro (10s): Name and assignment purpose.
2. Show repo structure (15s).
3. Explain config.yaml and how it controls files (20s).
4. Run pipeline and show logs (90s).
5. Show resulting SQLite DB (open /mnt/data/pyflow_demo.db) or run a quick select (30s).
6. Explain tests and run pytest (30s).
7. Outro (10s).
