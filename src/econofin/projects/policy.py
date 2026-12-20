"""End-to-end linear tax policy simulation."""
from econofin.economics.micro import tax_incidence


def policy_simulator(demand_intercept, demand_slope, supply_intercept, supply_slope, tax_per_unit):
    """Run a classroom linear per-unit-tax model; this is not a structural estimate."""
    return tax_incidence(
        demand_intercept=demand_intercept, demand_slope=demand_slope,
        supply_intercept=supply_intercept, supply_slope=supply_slope,
        tax_per_unit=tax_per_unit,
    )
