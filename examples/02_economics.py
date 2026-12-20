import econofin as ef

market = ef.economics.market_equilibrium(
    demand_intercept=100, demand_slope=2, supply_intercept=10, supply_slope=1,
)
print("Equilibrium:", market)

policy = ef.projects.policy_simulator(
    demand_intercept=100, demand_slope=2, supply_intercept=10, supply_slope=1,
    tax_per_unit=6,
)
print("Post-tax quantity:", policy.post_tax_equilibrium.quantity)
print("Tax revenue:", policy.tax_revenue)
print("Deadweight loss:", policy.deadweight_loss)
