"""Combined capital-budgeting workflow."""
from econofin.core.exceptions import ConvergenceError, InsufficientDataError
from econofin.core.models import ProjectEvaluation
from econofin.core.validation import positive, rate, finite_sequence
from econofin.finmath.cashflows import (
    discounted_payback_period, irr, mirr, npv, payback_period, profitability_index,
)


def project_evaluator(initial_investment, cash_flows, discount_rate, *, finance_rate=None, reinvest_rate=None):
    """Evaluate an investment; cash_flows contains future flows only."""
    investment = positive("initial_investment", initial_investment)
    future = finite_sequence("cash_flows", cash_flows, minimum_length=1)
    discount = rate("discount_rate", discount_rate, lower_bound=-1.0)
    combined = (-investment, *future)
    calculated_irr = None
    calculated_mirr = None
    try:
        calculated_irr = irr(combined)
    except (ConvergenceError, InsufficientDataError):
        pass
    if finance_rate is not None and reinvest_rate is not None:
        calculated_mirr = mirr(combined, finance_rate, reinvest_rate)
    elif (finance_rate is None) != (reinvest_rate is None):
        raise ValueError("finance_rate and reinvest_rate must either both be supplied or both omitted.")
    return ProjectEvaluation(
        cash_flows=combined, npv=npv(discount, combined), irr=calculated_irr,
        mirr=calculated_mirr, payback_period=payback_period(combined),
        discounted_payback_period=discounted_payback_period(discount, combined),
        profitability_index=profitability_index(discount, combined),
    )
