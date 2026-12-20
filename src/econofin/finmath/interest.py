"""Interest, compounding, discounting, and inflation calculations.

Rates are decimals: 0.08 represents 8%. All monetary values use the same currency unit.
"""

import math

from econofin.core.exceptions import InvalidInputError, InvalidRateError
from econofin.core.validation import positive, positive_int, rate


def simple_interest(principal: float, annual_rate: float, years: float) -> float:
    """Return simple interest earned: principal * annual_rate * years."""
    p = positive("principal", principal, allow_zero=True)
    r = rate("annual_rate", annual_rate, lower_bound=-1.0)
    t = positive("years", years, allow_zero=True)
    return p * r * t


def compound_interest(
    principal: float, annual_rate: float, years: float, compounds_per_year: int = 1
) -> float:
    """Return interest earned (future value minus principal) with periodic compounding."""
    p = positive("principal", principal, allow_zero=True)
    r = rate("annual_rate", annual_rate, lower_bound=-1.0)
    t = positive("years", years, allow_zero=True)
    n = positive_int("compounds_per_year", compounds_per_year)
    base = 1.0 + r / n
    if base < 0 and not float(t * n).is_integer():
        raise InvalidRateError("The compounding base cannot be negative for fractional periods.")
    return p * (base ** (n * t) - 1.0)


def future_value(
    principal: float, annual_rate: float, years: float, compounds_per_year: int = 1
) -> float:
    """Return the future value of a lump sum with periodic compounding."""
    p = positive("principal", principal, allow_zero=True)
    return p + compound_interest(p, annual_rate, years, compounds_per_year)


def present_value(future_amount: float, annual_rate: float, years: float) -> float:
    """Discount a future amount using annual compounding."""
    amount = positive("future_amount", future_amount, allow_zero=True)
    r = rate("annual_rate", annual_rate, lower_bound=-1.0)
    t = positive("years", years, allow_zero=True)
    base = 1.0 + r
    if base <= 0:
        raise InvalidRateError("annual_rate must be greater than -1.")
    return amount / (base**t)


def discount_factor(annual_rate: float, periods: float) -> float:
    """Return 1 / (1 + annual_rate) ** periods."""
    r = rate("annual_rate", annual_rate, lower_bound=-1.0)
    t = positive("periods", periods, allow_zero=True)
    return 1.0 / ((1.0 + r) ** t)


def effective_annual_rate(nominal_rate: float, compounds_per_year: int) -> float:
    """Convert a nominal annual rate to an effective annual rate."""
    r = rate("nominal_rate", nominal_rate, lower_bound=-1.0)
    n = positive_int("compounds_per_year", compounds_per_year)
    if 1.0 + r / n <= 0:
        raise InvalidRateError("nominal_rate produces a non-positive periodic growth factor.")
    return (1.0 + r / n) ** n - 1.0


def nominal_annual_rate(effective_rate: float, compounds_per_year: int) -> float:
    """Convert an effective annual rate to a nominal rate compounded n times per year."""
    ear = rate("effective_rate", effective_rate, lower_bound=-1.0)
    n = positive_int("compounds_per_year", compounds_per_year)
    return n * ((1.0 + ear) ** (1.0 / n) - 1.0)


def continuous_compounding(principal: float, annual_rate: float, years: float) -> float:
    """Return future value under continuous compounding: P * exp(r*t)."""
    p = positive("principal", principal, allow_zero=True)
    r = rate("annual_rate", annual_rate)
    t = positive("years", years, allow_zero=True)
    exponent = r * t
    if exponent > 700:
        raise InvalidInputError("Inputs would overflow a floating-point result.")
    return p * math.exp(exponent)


def real_interest_rate(nominal_rate: float, inflation_rate: float) -> float:
    """Return the exact Fisher real rate: (1+nominal)/(1+inflation)-1."""
    nominal = rate("nominal_rate", nominal_rate, lower_bound=-1.0)
    inflation = rate("inflation_rate", inflation_rate, lower_bound=-1.0)
    return (1.0 + nominal) / (1.0 + inflation) - 1.0


def inflation_adjusted_value(nominal_amount: float, inflation_rate: float, years: float) -> float:
    """Express a nominal future amount in today's purchasing-power units."""
    amount = positive("nominal_amount", nominal_amount, allow_zero=True)
    inflation = rate("inflation_rate", inflation_rate, lower_bound=-1.0)
    t = positive("years", years, allow_zero=True)
    return amount / ((1.0 + inflation) ** t)
