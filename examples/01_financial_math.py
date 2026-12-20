import econofin as ef

future = ef.finmath.future_value(10_000, annual_rate=0.08, years=5, compounds_per_year=12)
print(f"Future value: {future:,.2f}")

flows = [-100_000, 30_000, 35_000, 40_000, 45_000]
print("NPV:", ef.finmath.npv(0.12, flows))
print("IRR:", ef.finmath.irr(flows))
