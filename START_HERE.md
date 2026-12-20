# Start Here — Econofin Toolkit

The source code, tests, examples, docs, and CI workflows are now in this GitHub repository.

## Local setup

1. Install Python 3.10 or newer.
2. Clone the repository or download its ZIP from GitHub.
3. In the project directory, run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -e ".[dev]"
py -m pytest
```

## Package layout

- `src/econofin/finmath`: interest, cash flows, loans.
- `src/econofin/economics`: introductory micro and macro calculations.
- `src/econofin/accounting`: financial ratios.
- `src/econofin/data`: CSV and record helpers.
- `src/econofin/projects`: end-to-end project workflows.
- `tests/`: automated tests.
- `examples/`: runnable examples.

## PyPI publishing — do this only after review

The GitHub Actions publish workflow runs only when a GitHub Release is published. Before creating a release:

1. Confirm the distribution name `econofin-toolkit` is available on PyPI.
2. Create a PyPI account and configure a Trusted Publisher for this GitHub repository.
3. Create a GitHub environment named `pypi`.
4. Run the test suite and review the package metadata.
5. Only then create a release tag such as `v0.1.0`.

Never share passwords, verification codes, recovery codes, or API tokens in chat or commit them to the repository. The package currently has no live market-data API integrations.
