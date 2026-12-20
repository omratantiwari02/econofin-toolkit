"""Introductory microeconomics calculations.

Linear market model: Qd = a - bP and Qs = c + dP. Slopes are positive magnitudes.
"""
from econofin.core.exceptions import InvalidInputError
from econofin.core.models import MarketEquilibrium, PolicySimulationResult
from econofin.core.validation import positive, as_real


def _elasticity(p0, p1, q0, q1, method):
    p0, p1 = positive("initial_price", p0), positive("final_price", p1)
    q0, q1 = positive("initial_quantity", q0), positive("final_quantity", q1)
    dp, dq = p1 - p0, q1 - q0
    if method == "midpoint":
        p_base, q_base = (p0 + p1) / 2, (q0 + q1) / 2
    elif method == "point":
        p_base, q_base = p0, q0
    else:
        raise InvalidInputError("method must be 'midpoint' or 'point'.")
    if dp == 0:
        raise InvalidInputError("Prices must differ to calculate elasticity.")
    return (dq / q_base) / (dp / p_base)


def demand_elasticity(initial_price, final_price, initial_quantity, final_quantity, method="midpoint"):
    return _elasticity(initial_price, final_price, initial_quantity, final_quantity, method)


def supply_elasticity(initial_price, final_price, initial_quantity, final_quantity, method="midpoint"):
    return _elasticity(initial_price, final_price, initial_quantity, final_quantity, method)


def income_elasticity(initial_income, final_income, initial_quantity, final_quantity, method="midpoint"):
    return _elasticity(initial_income, final_income, initial_quantity, final_quantity, method)


def cross_price_elasticity(initial_other_price, final_other_price, initial_quantity, final_quantity, method="midpoint"):
    return _elasticity(initial_other_price, final_other_price, initial_quantity, final_quantity, method)


def market_equilibrium(demand_intercept, demand_slope, supply_intercept, supply_slope):
    a = positive("demand_intercept", demand_intercept, allow_zero=True)
    b = positive("demand_slope", demand_slope)
    c = as_real("supply_intercept", supply_intercept)
    d = positive("supply_slope", supply_slope, allow_zero=True)
    price = (a - c) / (b + d)
    quantity = a - b * price
    if price < 0 or quantity < 0:
        raise InvalidInputError("Curves do not produce a non-negative equilibrium.")
    return MarketEquilibrium(price=price, quantity=quantity)


def consumer_surplus(choke_price, market_price, quantity):
    choke = positive("choke_price", choke_price, allow_zero=True)
    price = positive("market_price", market_price, allow_zero=True)
    q = positive("quantity", quantity, allow_zero=True)
    if choke < price:
        raise InvalidInputError("choke_price cannot be below market_price.")
    return 0.5 * (choke - price) * q


def producer_surplus(supply_intercept_price, market_price, quantity):
    intercept = as_real("supply_intercept_price", supply_intercept_price)
    price = positive("market_price", market_price, allow_zero=True)
    q = positive("quantity", quantity, allow_zero=True)
    if intercept > price:
        raise InvalidInputError("supply intercept cannot exceed market price.")
    return 0.5 * (price - intercept) * q


def tax_revenue(quantity, tax_per_unit):
    return positive("quantity", quantity, allow_zero=True) * positive("tax_per_unit", tax_per_unit, allow_zero=True)


def deadweight_loss(original_quantity, new_quantity, tax_per_unit):
    q0 = positive("original_quantity", original_quantity, allow_zero=True)
    q1 = positive("new_quantity", new_quantity, allow_zero=True)
    tax = positive("tax_per_unit", tax_per_unit, allow_zero=True)
    if q1 > q0:
        raise InvalidInputError("new_quantity cannot exceed original_quantity.")
    return 0.5 * tax * (q0 - q1)


def tax_incidence(demand_intercept, demand_slope, supply_intercept, supply_slope, tax_per_unit):
    a = positive("demand_intercept", demand_intercept, allow_zero=True)
    b = positive("demand_slope", demand_slope)
    c = as_real("supply_intercept", supply_intercept)
    d = positive("supply_slope", supply_slope, allow_zero=True)
    tax = positive("tax_per_unit", tax_per_unit, allow_zero=True)
    before = market_equilibrium(a, b, c, d)
    consumer_price = (a - c + tax) / (b + d)
    producer_price = consumer_price - tax
    q_after = a - b * consumer_price
    if q_after < -1e-10:
        raise InvalidInputError("Tax is too high; calculated quantity is negative.")
    q_after = max(0.0, q_after)
    after = MarketEquilibrium(price=consumer_price, quantity=q_after)
    choke = a / b
    supply_intercept_price = -c / d if d > 0 else 0.0
    cs_before = consumer_surplus(choke, before.price, before.quantity)
    cs_after = consumer_surplus(choke, consumer_price, q_after)
    ps_before = producer_surplus(supply_intercept_price, before.price, before.quantity)
    ps_after = max(0.0, 0.5 * (producer_price - supply_intercept_price) * q_after)
    return PolicySimulationResult(
        initial_equilibrium=before, post_tax_equilibrium=after,
        consumer_price=consumer_price, producer_price=producer_price, tax_per_unit=tax,
        tax_revenue=tax_revenue(q_after, tax),
        consumer_burden_per_unit=consumer_price - before.price,
        producer_burden_per_unit=before.price - producer_price,
        deadweight_loss=deadweight_loss(before.quantity, q_after, tax),
        consumer_surplus_before=cs_before, consumer_surplus_after=cs_after,
        producer_surplus_before=ps_before, producer_surplus_after=ps_after,
    )


def cobb_douglas_output(productivity, labor, capital, alpha, beta):
    a = positive("productivity", productivity, allow_zero=True)
    l = positive("labor", labor, allow_zero=True)
    k = positive("capital", capital, allow_zero=True)
    av = positive("alpha", alpha, allow_zero=True)
    bv = positive("beta", beta, allow_zero=True)
    return a * l**av * k**bv
