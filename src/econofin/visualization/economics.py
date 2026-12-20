"""Optional Matplotlib charts for economics examples."""
from econofin.core.exceptions import MissingDependencyError


def plot_supply_demand(demand_intercept, demand_slope, supply_intercept, supply_slope, *, points=100, ax=None):
    """Plot linear demand and supply curves; return the Matplotlib Axes object."""
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise MissingDependencyError(
            "plot_supply_demand requires Matplotlib. Install with: pip install 'econofin-toolkit[viz]'"
        ) from exc
    if isinstance(points, bool) or not isinstance(points, int) or points < 2:
        raise ValueError("points must be an integer greater than or equal to 2.")
    if ax is None:
        _, ax = plt.subplots()
    max_price = max(1.0, demand_intercept / demand_slope * 1.1)
    prices = [max_price * i / (points - 1) for i in range(points)]
    demand = [demand_intercept - demand_slope * p for p in prices]
    supply = [supply_intercept + supply_slope * p for p in prices]
    ax.plot(prices, demand, label="Demand")
    ax.plot(prices, supply, label="Supply")
    ax.set_xlabel("Price")
    ax.set_ylabel("Quantity")
    ax.set_title("Linear demand and supply")
    ax.legend()
    ax.grid(True, alpha=0.25)
    return ax
