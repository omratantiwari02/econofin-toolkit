"""Cash-flow valuation and investment appraisal."""

import math

from econofin.core.exceptions import ConvergenceError, InsufficientDataError, InvalidInputError
from econofin.core.validation import finite_sequence, rate


def npv(discount_rate: float, cash_flows: tuple[float, ...] | list[float]) -> float:
    """Calculate NPV with cash_flows[0] occurring at time zero (not discounted)."""
    r = rate("discount_rate", discount_rate, lower_bound=-1.0)
    flows = finite_sequence("cash_flows", cash_flows)
    return math.fsum(cf / ((1.0 + r) ** period) for period, cf in enumerate(flows))


def _bisect_root(function, low: float, high: float, tolerance: float, max_iterations: int) -> float:
    f_low, f_high = function(low), function(high)
    if f_low == 0:
        return low
    if f_high == 0:
        return high
    if f_low * f_high > 0:
        raise ConvergenceError("The selected interval does not bracket a root.")
    for _ in range(max_iterations):
        mid = (low + high) / 2.0
        f_mid = function(mid)
        if abs(f_mid) <= tolerance or abs(high - low) <= tolerance:
            return mid
        if f_low * f_mid <= 0:
            high, f_high = mid, f_mid
        else:
            low, f_low = mid, f_mid
    raise ConvergenceError("IRR solver did not converge within max_iterations.")


def irr(
    cash_flows: tuple[float, ...] | list[float], *, tolerance: float = 1e-10,
    max_iterations: int = 1_000,
) -> float:
    """Find one periodic IRR using bisection.

    Conventional cash flows (one sign change) normally have one economically meaningful
    root. Non-conventional cash flows can have multiple IRRs; this function returns a
    root it can bracket and does not claim to identify every root.
    """
    flows = finite_sequence("cash_flows", cash_flows, minimum_length=2)
    if not (any(x < 0 for x in flows) and any(x > 0 for x in flows)):
        raise InsufficientDataError("IRR requires at least one negative and one positive cash flow.")
    tol = rate("tolerance", tolerance, lower_bound=0.0)
    if tol == 0:
        raise InvalidInputError("tolerance must be greater than zero.")
    if isinstance(max_iterations, bool) or not isinstance(max_iterations, int) or max_iterations <= 0:
        raise InvalidInputError("max_iterations must be a positive integer.")

    fn = lambda candidate: npv(candidate, flows)
    candidates = [
        -0.999999, -0.99, -0.9, -0.75, -0.5, -0.25, 0.0,
        0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0, 25.0, 100.0,
    ]
    previous = candidates[0]
    previous_value = fn(previous)
    for current in candidates[1:]:
        current_value = fn(current)
        if previous_value == 0 or current_value == 0 or previous_value * current_value < 0:
            return _bisect_root(fn, previous, current, tol, max_iterations)
        previous, previous_value = current, current_value
    raise ConvergenceError("Could not bracket an IRR root in the searched rate range.")


def mirr(
    cash_flows: tuple[float, ...] | list[float], finance_rate: float, reinvest_rate: float
) -> float:
    """Calculate modified IRR with separate finance and reinvestment rates."""
    flows = finite_sequence("cash_flows", cash_flows, minimum_length=2)
    finance = rate("finance_rate", finance_rate, lower_bound=-1.0)
    reinvest = rate("reinvest_rate", reinvest_rate, lower_bound=-1.0)
    periods = len(flows) - 1
    present_outflows = math.fsum(
        cf / ((1.0 + finance) ** i) for i, cf in enumerate(flows) if cf < 0
    )
    future_inflows = math.fsum(
        cf * ((1.0 + reinvest) ** (periods - i)) for i, cf in enumerate(flows) if cf > 0
    )
    if present_outflows == 0 or future_inflows <= 0:
        raise InsufficientDataError("MIRR requires at least one negative and one positive cash flow.")
    return (future_inflows / -present_outflows) ** (1.0 / periods) - 1.0


def payback_period(cash_flows: tuple[float, ...] | list[float]) -> float | None:
    """Return fractional periods to recover the initial outflow; None if never recovered."""
    flows = finite_sequence("cash_flows", cash_flows, minimum_length=2)
    cumulative = flows[0]
    if cumulative >= 0:
        return 0.0
    for period, flow in enumerate(flows[1:], start=1):
        previous = cumulative
        cumulative += flow
        if cumulative >= 0 and flow > 0:
            return (period - 1) + (-previous / flow)
    return None


def discounted_payback_period(
    discount_rate: float, cash_flows: tuple[float, ...] | list[float]
) -> float | None:
    """Return discounted payback period, or None if discounted inflows never recover cost."""
    r = rate("discount_rate", discount_rate, lower_bound=-1.0)
    flows = finite_sequence("cash_flows", cash_flows, minimum_length=2)
    discounted = tuple(cf / ((1.0 + r) ** i) for i, cf in enumerate(flows))
    return payback_period(discounted)


def profitability_index(discount_rate: float, cash_flows: tuple[float, ...] | list[float]) -> float:
    """Return PV of positive future flows divided by absolute initial investment."""
    r = rate("discount_rate", discount_rate, lower_bound=-1.0)
    flows = finite_sequence("cash_flows", cash_flows, minimum_length=2)
    if flows[0] >= 0:
        raise InvalidInputError("cash_flows[0] must be a negative initial investment.")
    pv_inflows = math.fsum(
        cf / ((1.0 + r) ** i) for i, cf in enumerate(flows[1:], start=1) if cf > 0
    )
    return pv_inflows / abs(flows[0])
