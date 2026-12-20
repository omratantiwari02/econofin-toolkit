# Econofin Toolkit

**A Python toolkit for finance, economics, and quantitative analysis.**

Econofin is an early-stage, open-source educational library. Version 0.1.0 focuses on financial mathematics, introductory micro/macro economics, selected accounting ratios, CSV helpers, and practical analysis workflows.

> Alpha software: APIs may change before v1.0. Results depend on the assumptions and inputs supplied. This package is not investment advice and does not fetch live market data.

## Installation

```bash
python -m pip install econofin-toolkit
```

Import the package as:

```python
import econofin as ef
```

## Quick examples

### Financial mathematics

```python
import econofin as ef

fv = ef.finmath.future_value(
    10_000, annual_rate=0.08, years=5, compounds_per_year=12
)
print(fv)

flows = [-100_000, 30_000, 35_000, 40_000, 45_000]
print(ef.finmath.npv(0.12, flows))
print(ef.finmath.irr(flows))
```

### Economics

```python
import econofin as ef

equilibrium = ef.economics.market_equilibrium(
    demand_intercept=100,
    demand_slope=2,
    supply_intercept=10,
    supply_slope=1,
)
print(equilibrium.price, equilibrium.quantity)
```

### Business analysis

```python
import econofin as ef

result = ef.projects.unit_economics(
    selling_price=500,
    variable_cost_per_unit=200,
    fixed_costs=100_000,
    units_sold=1_000,
)
print(result.break_even_quantity, result.operating_profit)
```

## What's included in 0.1.0

- **finmath:** interest, compounding, present/future value, NPV, IRR, MIRR, payback, loans and amortization.
- **economics:** demand/supply elasticities, linear market equilibrium, tax incidence, surplus, Cobb-Douglas production, macro indicators.
- **accounting:** liquidity, leverage, profitability and coverage ratios.
- **data:** CSV reading, record validation, missing-value summaries and numeric descriptions.
- **education:** short formula and interpretation explanations.
- **projects:** unit economics, policy simulation and project evaluation.
- **visualization:** optional supply-demand plot (install the viz extra).

## Optional dependencies

```bash
pip install "econofin-toolkit[data]"
pip install "econofin-toolkit[econometrics]"
pip install "econofin-toolkit[viz]"
pip install "econofin-toolkit[all]"
```

## Development

```bash
git clone https://github.com/omratantiwari02/econofin-toolkit.git
cd econofin-toolkit
python -m venv .venv
python -m pip install -e ".[dev]"
python -m pytest
```

See [Getting Started](docs/GETTING_STARTED.md), [API conventions](docs/API_DESIGN.md), [Roadmap](docs/ROADMAP.md), and [Contributing](CONTRIBUTING.md).

## Conventions and limitations

- Rates are decimals: `0.08` means 8%.
- Monetary inputs must use the same currency and price basis. No currency conversion is performed.
- NPV treats the first cash flow as time zero.
- IRR returns one root it can bracket; non-conventional cash flows may have multiple roots.
- Economic models are simplified classroom models, not empirical estimates.
- Inputs are not silently mutated or imputed.

## License

MIT. See [LICENSE](LICENSE).
