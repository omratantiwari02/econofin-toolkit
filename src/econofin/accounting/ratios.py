"""Common accounting ratios. Inputs should use consistent currency units and periods."""

from econofin.core.exceptions import InvalidInputError
from econofin.core.validation import positive, as_real


def _divide(numerator: float, denominator: float, denominator_name: str) -> float:
    n = as_real("numerator", numerator)
    d = as_real(denominator_name, denominator)
    if d == 0:
        raise InvalidInputError(f"{denominator_name} cannot be zero.")
    return n / d


def current_ratio(current_assets: float, current_liabilities: float) -> float:
    """Current assets divided by current liabilities."""
    return _divide(current_assets, current_liabilities, "current_liabilities")


def quick_ratio(current_assets: float, inventory: float, current_liabilities: float) -> float:
    """(Current assets - inventory) / current liabilities."""
    return _divide(as_real("current_assets", current_assets) - as_real("inventory", inventory),
                   current_liabilities, "current_liabilities")


def cash_ratio(cash_and_equivalents: float, current_liabilities: float) -> float:
    """Cash and equivalents divided by current liabilities."""
    return _divide(cash_and_equivalents, current_liabilities, "current_liabilities")


def debt_to_equity(total_debt: float, total_equity: float) -> float:
    """Total debt divided by total equity."""
    return _divide(total_debt, total_equity, "total_equity")


def debt_ratio(total_liabilities: float, total_assets: float) -> float:
    """Total liabilities divided by total assets."""
    return _divide(total_liabilities, total_assets, "total_assets")


def gross_margin(revenue: float, cost_of_goods_sold: float) -> float:
    """(Revenue - COGS) / revenue."""
    rev = positive("revenue", revenue)
    cogs = as_real("cost_of_goods_sold", cost_of_goods_sold)
    return (rev - cogs) / rev


def operating_margin(revenue: float, operating_income: float) -> float:
    """Operating income divided by revenue."""
    return as_real("operating_income", operating_income) / positive("revenue", revenue)


def net_profit_margin(revenue: float, net_income: float) -> float:
    """Net income divided by revenue."""
    return as_real("net_income", net_income) / positive("revenue", revenue)


def interest_coverage(ebit: float, interest_expense: float) -> float:
    """EBIT divided by interest expense."""
    return _divide(ebit, interest_expense, "interest_expense")


def return_on_assets(net_income: float, average_total_assets: float) -> float:
    """Net income divided by average total assets."""
    return _divide(net_income, average_total_assets, "average_total_assets")


def return_on_equity(net_income: float, average_equity: float) -> float:
    """Net income divided by average equity."""
    return _divide(net_income, average_equity, "average_equity")


def working_capital(current_assets: float, current_liabilities: float) -> float:
    """Current assets minus current liabilities."""
    return as_real("current_assets", current_assets) - as_real("current_liabilities", current_liabilities)
