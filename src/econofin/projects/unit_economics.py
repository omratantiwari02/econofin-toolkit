"""A compact unit-economics workflow for early-stage business analysis."""
import math
from econofin.core.exceptions import InvalidInputError
from econofin.core.models import UnitEconomicsResult
from econofin.core.validation import positive


def unit_economics(selling_price, variable_cost_per_unit, fixed_costs, units_sold):
    """Calculate contribution, break-even, and operating profit for one product."""
    price = positive("selling_price", selling_price, allow_zero=True)
    variable = positive("variable_cost_per_unit", variable_cost_per_unit, allow_zero=True)
    fixed = positive("fixed_costs", fixed_costs, allow_zero=True)
    if isinstance(units_sold, bool) or not isinstance(units_sold, int) or units_sold < 0:
        raise InvalidInputError("units_sold must be a non-negative integer.")
    contribution = price - variable
    margin_percent = contribution / price if price else 0.0
    if contribution > 0:
        beq = math.ceil(fixed / contribution)
        ber = beq * price
        above = units_sold - beq
    else:
        beq = ber = above = None
    profit = contribution * units_sold - fixed
    return UnitEconomicsResult(
        contribution_per_unit=contribution, contribution_margin=contribution * units_sold,
        contribution_margin_percent=margin_percent, break_even_quantity=beq,
        break_even_revenue=ber, operating_profit=profit, units_above_break_even=above,
    )
