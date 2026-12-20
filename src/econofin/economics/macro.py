"""Selected macroeconomic indicator calculations."""

from econofin.core.exceptions import InvalidInputError
from econofin.core.validation import positive, as_real


def percentage_change(initial_value: float, final_value: float) -> float:
    """Return percentage change as a decimal."""
    initial = as_real("initial_value", initial_value)
    final = as_real("final_value", final_value)
    if initial == 0:
        raise InvalidInputError("initial_value cannot be zero for percentage change.")
    return (final - initial) / abs(initial)


def inflation_rate(initial_price_index: float, final_price_index: float) -> float:
    initial = positive("initial_price_index", initial_price_index)
    final = positive("final_price_index", final_price_index)
    return (final - initial) / initial


def real_gdp_growth(initial_real_gdp: float, final_real_gdp: float) -> float:
    return percentage_change(initial_real_gdp, final_real_gdp)


def gdp_deflator(nominal_gdp_value: float, real_gdp_value: float) -> float:
    nominal = positive("nominal_gdp_value", nominal_gdp_value, allow_zero=True)
    real = positive("real_gdp_value", real_gdp_value)
    return (nominal / real) * 100.0


def nominal_gdp(expenditure_components: dict[str, float]) -> float:
    if not isinstance(expenditure_components, dict) or not expenditure_components:
        raise InvalidInputError("expenditure_components must be a non-empty dictionary.")
    return sum(as_real(f"expenditure_components[{key!r}]", value)
               for key, value in expenditure_components.items())


def real_wage(nominal_wage: float, price_index: float, base_index: float = 100.0) -> float:
    wage = positive("nominal_wage", nominal_wage, allow_zero=True)
    index = positive("price_index", price_index)
    base = positive("base_index", base_index)
    return wage * base / index


def unemployment_rate(unemployed: float, labor_force: float) -> float:
    u = positive("unemployed", unemployed, allow_zero=True)
    lf = positive("labor_force", labor_force)
    if u > lf:
        raise InvalidInputError("unemployed cannot exceed labor_force.")
    return u / lf


def debt_to_gdp(government_debt: float, nominal_gdp_value: float) -> float:
    debt = positive("government_debt", government_debt, allow_zero=True)
    gdp = positive("nominal_gdp_value", nominal_gdp_value)
    return debt / gdp
