import pytest
from econofin.core.exceptions import InvalidInputError
from econofin.economics import (
    cobb_douglas_output, demand_elasticity, inflation_rate, market_equilibrium,
    tax_incidence, unemployment_rate,
)


def test_midpoint_demand_elasticity():
    assert demand_elasticity(10, 12, 100, 80) == pytest.approx(-1.2222222222)


def test_linear_market_equilibrium():
    result = market_equilibrium(100, 2, 10, 1)
    assert result.price == pytest.approx(30)
    assert result.quantity == pytest.approx(40)


def test_tax_policy_simulation():
    result = tax_incidence(100, 2, 10, 1, 6)
    assert result.post_tax_equilibrium.quantity < result.initial_equilibrium.quantity
    assert result.tax_revenue > 0
    assert result.deadweight_loss > 0
    assert result.consumer_price - result.producer_price == pytest.approx(6)


def test_cobb_douglas():
    assert cobb_douglas_output(1, 4, 9, 0.5, 0.5) == pytest.approx(6)


def test_macro_functions():
    assert inflation_rate(100, 105) == pytest.approx(0.05)
    assert unemployment_rate(5, 100) == pytest.approx(0.05)


def test_invalid_elasticity_method():
    with pytest.raises(InvalidInputError):
        demand_elasticity(10, 12, 100, 80, method="wrong")
