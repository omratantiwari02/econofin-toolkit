# Contributing

Thanks for considering a contribution.

## Development setup

```bash
python -m venv .venv
pip install -e ".[dev]"
pytest
```

## Contribution rules

- Add tests for every new public function and reported bug.
- Document formulas, units, assumptions, and edge cases.
- Use decimal rates (0.05 means 5%).
- Do not round intermediate calculations.
- Do not silently drop or mutate user observations.
- Keep optional dependencies lazy.
- Do not claim correlation proves causation.
- Update documentation when adding public APIs.

Pull requests should describe the change, assumptions, tests run, and compatibility impact.
