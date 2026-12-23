# StreamVault

A fictional streaming platform and its subscription calculator, used for an
advanced GitHub release management and hotfix demonstration.

The calculator provides `calculate_annual_price(monthly_price)`, which applies
StreamVault's intended **20% annual subscription discount** to a monthly price.

## Known issue (intentional)

`calculator.py` currently applies a **10% discount** instead of 20%. The unit
test suite reflects the correct 20% discount, so the failing test is expected in
this starter state and will be addressed during the hotfix workflow.

## Running the tests

From this directory:

```bash
python3 -m unittest -v
```

Or directly:

```bash
python3 test_calculator.py
```

To try the calculator by itself:

```bash
python3 calculator.py
```

## Project structure

- `calculator.py` — subscription pricing logic
- `test_calculator.py` — `unittest` test suite
- `README.md` — this file
- `.gitignore` — ignores Python cache files and virtual environments

Uses only the Python standard library. All data is fictional and local.
