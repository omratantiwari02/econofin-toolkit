import math
import pytest
from econofin.core.exceptions import InvalidInputError, InsufficientDataError
from econofin.finmath import (
    amortization_schedule, compound_interest, effective_annual_rate, future_value,
    irr, loan_payment, mirr, npv, payback_period, present_value,
)


def test_compound_interest_and_future_value():
    assert compound_interest(1_000, 0.10, 2, 1) == pytest.approx(210)
    assert future_value(1_000, 0.10, 2, 1) == pytest.approx(1_210)


def test_present_value_is_inverse_of_future_value():
    fv = future_value(5_000, 0.06, 3)
    assert present_value(fv, 0.06, 3) == pytest.approx(5_000)


def test_effective_rate():
    assert effective_annual_rate(0.12, 12) == pytest.approx((1 + 0.01) ** 12 - 1)


def test_npv_includes_time_zero_cash_flow():
    assert npv(0.10, [-100, 60, 60]) == pytest.approx(4.13223140496)


def test_irr_solves_npv_zero():
    flows = [-100, 60, 60]
    result = irr(flows)
    assert npv(result, flows) == pytest.approx(0, abs=1e-8)


def test_irr_requires_inflows_and_outflows():
    with pytest.raises(InsufficientDataError):
        irr([-100, -20, -10])


def test_mirr():
    assert mirr([-100, 60, 60], finance_rate=0.10, reinvest_rate=0.08) > 0


def test_payback_interpolates():
    assert payback_period([-100, 40, 80]) == pytest.approx(1.75)


def test_loan_payment_and_schedule():
    payment = loan_payment(120_000, 0.12, 1, 12)
    assert payment == pytest.approx(10_661.85, abs=0.02)
    schedule = amortization_schedule(120_000, 0.12, 1, 12)
    assert len(schedule) == 12
    assert schedule[-1]["closing_balance"] == pytest.approx(0)
    assert math.fsum(row["principal"] for row in schedule) == pytest.approx(120_000)


def test_invalid_rate_is_rejected():
    with pytest.raises(InvalidInputError):
        future_value(100, -1.2, 2)
