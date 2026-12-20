"""Static, beginner-friendly explanations for selected metrics."""

_METRICS = {
    "npv": {
        "name": "Net present value (NPV)",
        "formula": "NPV = sum(CF_t / (1 + r)^t), with CF_0 at t=0",
        "meaning": "The present value of all project cash flows, including the initial outflow.",
        "interpretation": "Under the supplied assumptions, positive NPV means discounted inflows exceed outflows.",
        "caveat": "The result depends on the cash-flow forecast, discount rate, timing, and currency consistency.",
    },
    "irr": {
        "name": "Internal rate of return (IRR)",
        "formula": "The rate r for which NPV(r) = 0",
        "meaning": "The periodic discount rate that makes the project's net present value equal to zero.",
        "interpretation": "Compare with a suitable hurdle rate, while considering project scale and timing.",
        "caveat": "Non-conventional cash flows can produce multiple IRRs or no real IRR.",
    },
    "cagr": {
        "name": "Compound annual growth rate (CAGR)",
        "formula": "(Ending value / Beginning value)^(1 / years) - 1",
        "meaning": "The constant annual growth rate that links beginning and ending values.",
        "interpretation": "It smooths the path into one annualized rate; it does not describe volatility along the way.",
        "caveat": "It requires positive beginning and ending values and a meaningful elapsed period.",
    },
    "price_elasticity": {
        "name": "Price elasticity of demand",
        "formula": "% change in quantity demanded / % change in price",
        "meaning": "Measures how responsive quantity demanded is to a price change.",
        "interpretation": "The sign is commonly negative for ordinary downward-sloping demand; magnitude describes responsiveness.",
        "caveat": "A calculated elasticity from two observations is descriptive and does not by itself prove causality.",
    },
    "current_ratio": {
        "name": "Current ratio",
        "formula": "Current assets / Current liabilities",
        "meaning": "A balance-sheet measure comparing short-term assets with short-term obligations.",
        "interpretation": "A larger value means more current assets per unit of current liabilities, but context matters.",
        "caveat": "Asset quality, industry, timing, and off-balance-sheet commitments also matter.",
    },
}


def available_metrics() -> tuple[str, ...]:
    return tuple(sorted(_METRICS))


def explain_metric(name: str) -> dict[str, str]:
    key = name.strip().lower()
    if key not in _METRICS:
        choices = ", ".join(available_metrics())
        raise KeyError(f"No explanation for {name!r}. Available metrics: {choices}")
    return dict(_METRICS[key])
