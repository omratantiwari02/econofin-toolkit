import pytest
from econofin.accounting import current_ratio, gross_margin, working_capital
from econofin.projects import project_evaluator, unit_economics


def test_accounting_ratios():
    assert current_ratio(200, 100) == pytest.approx(2)
    assert gross_margin(500, 300) == pytest.approx(0.4)
    assert working_capital(200, 100) == pytest.approx(100)


def test_unit_economics():
    result = unit_economics(500, 200, 100_000, 1_000)
    assert result.contribution_per_unit == pytest.approx(300)
    assert result.break_even_quantity == 334
    assert result.operating_profit == pytest.approx(200_000)


def test_project_evaluator():
    result = project_evaluator(100_000, [30_000, 35_000, 40_000, 45_000], 0.12)
    assert result.npv > 0
    assert result.irr is not None
    assert result.payback_period is not None
