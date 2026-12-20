import econofin as ef

result = ef.projects.unit_economics(
    selling_price=500, variable_cost_per_unit=200, fixed_costs=100_000, units_sold=1_000,
)
print("Contribution per unit:", result.contribution_per_unit)
print("Break-even units:", result.break_even_quantity)
print("Operating profit:", result.operating_profit)
