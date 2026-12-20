"""Typed result containers returned by higher-level workflows."""

from dataclasses import dataclass


@dataclass(frozen=True)
class MarketEquilibrium:
    price: float
    quantity: float


@dataclass(frozen=True)
class PolicySimulationResult:
    initial_equilibrium: MarketEquilibrium
    post_tax_equilibrium: MarketEquilibrium
    consumer_price: float
    producer_price: float
    tax_per_unit: float
    tax_revenue: float
    consumer_burden_per_unit: float
    producer_burden_per_unit: float
    deadweight_loss: float
    consumer_surplus_before: float
    consumer_surplus_after: float
    producer_surplus_before: float
    producer_surplus_after: float


@dataclass(frozen=True)
class UnitEconomicsResult:
    contribution_per_unit: float
    contribution_margin: float
    contribution_margin_percent: float
    break_even_quantity: int | None
    break_even_revenue: float | None
    operating_profit: float
    units_above_break_even: int | None


@dataclass(frozen=True)
class ProjectEvaluation:
    cash_flows: tuple[float, ...]
    npv: float
    irr: float | None
    mirr: float | None
    payback_period: float | None
    discounted_payback_period: float | None
    profitability_index: float | None
