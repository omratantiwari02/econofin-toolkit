"""Loan payment and amortization helpers."""

from econofin.core.exceptions import InvalidInputError
from econofin.core.validation import positive, positive_int, rate


def loan_payment(
    principal: float, annual_rate: float, years: float, payments_per_year: int = 12
) -> float:
    """Return the level periodic payment for a fully amortizing loan."""
    p = positive("principal", principal, allow_zero=True)
    annual = rate("annual_rate", annual_rate, lower_bound=-1.0)
    t = positive("years", years, allow_zero=True)
    frequency = positive_int("payments_per_year", payments_per_year)
    exact_periods = t * frequency
    periods = round(exact_periods)
    if abs(exact_periods - periods) > 1e-9:
        raise InvalidInputError("years * payments_per_year must be a whole number of periods.")
    if periods == 0 or p == 0:
        return 0.0
    periodic_rate = annual / frequency
    if periodic_rate == 0:
        return p / periods
    if 1.0 + periodic_rate <= 0:
        raise InvalidInputError("Periodic interest rate must be greater than -100%.")
    return p * periodic_rate / (1.0 - (1.0 + periodic_rate) ** (-periods))


def loan_balance(
    principal: float, annual_rate: float, payment: float, periods_paid: int,
    total_periods: int,
) -> float:
    """Return outstanding balance after periods_paid level payments."""
    p = positive("principal", principal, allow_zero=True)
    annual = rate("annual_rate", annual_rate, lower_bound=-1.0)
    pay = positive("payment", payment, allow_zero=True)
    if isinstance(periods_paid, bool) or not isinstance(periods_paid, int) or periods_paid < 0:
        raise InvalidInputError("periods_paid must be a non-negative integer.")
    total = positive_int("total_periods", total_periods)
    if periods_paid > total:
        raise InvalidInputError("periods_paid cannot exceed total_periods.")
    periodic_rate = annual / 12.0
    if periodic_rate == 0:
        return max(0.0, p - pay * periods_paid)
    balance = p * (1 + periodic_rate) ** periods_paid
    balance -= pay * (((1 + periodic_rate) ** periods_paid - 1) / periodic_rate)
    return max(0.0, balance)


def amortization_schedule(
    principal: float, annual_rate: float, years: float, payments_per_year: int = 12
) -> list[dict[str, float | int]]:
    """Return an amortization schedule as a list of period dictionaries."""
    p = positive("principal", principal, allow_zero=True)
    frequency = positive_int("payments_per_year", payments_per_year)
    payment = loan_payment(p, annual_rate, years, frequency)
    exact_periods = years * frequency
    periods = round(exact_periods)
    periodic_rate = annual_rate / frequency
    balance = p
    rows: list[dict[str, float | int]] = []
    for period in range(1, periods + 1):
        interest = balance * periodic_rate
        principal_paid = min(balance, payment - interest)
        if period == periods:
            principal_paid = balance
            payment_this_period = principal_paid + interest
        else:
            payment_this_period = payment
        closing = max(0.0, balance - principal_paid)
        rows.append({
            "period": period,
            "opening_balance": balance,
            "payment": payment_this_period,
            "principal": principal_paid,
            "interest": interest,
            "closing_balance": closing,
        })
        balance = closing
    return rows
