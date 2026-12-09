# python-starter

A fresh Python project with a virtual environment, formatting, linting, tests and CI.

## Layout

```
src/starter/     your code (import it as `from starter.stats import mean`)
tests/           pytest tests, files named test_*.py
notebooks/       Jupyter notebooks (outputs are stripped on commit)
.github/         GitHub Actions: runs Ruff + pytest on every push
```

## Set up on a new machine

```powershell
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pip install -e .
nbstripout --install
```

## Everyday commands

```powershell
ruff format .      # tidy code
ruff check --fix . # find and fix problems
pytest             # run tests
```

Add a package: `pip install <name>`, then add its name to `requirements.txt`.
