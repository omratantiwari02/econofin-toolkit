# API design conventions

- Rates are decimals (0.075 = 7.5%).
- Use keyword arguments in examples for clarity.
- Monetary inputs must share a currency and price basis; currency conversion is not performed.
- Document whether periods mean years, months, or payment periods.
- Basic computations return numeric values; multi-metric workflows return frozen dataclasses.
- Core functions should not require pandas or NumPy.
- DataFrame support belongs in optional adapters and must never silently mutate inputs.
- Use exceptions for invalid inputs; use None only when absence is expected (for example, payback not reached).
- NPV includes time-zero cash flow. IRR returns one root it can bracket.
