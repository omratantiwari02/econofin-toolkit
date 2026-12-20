"""Shared input validation. Public APIs use finite real numbers, not booleans."""

import math
from numbers import Real
from typing import Iterable

from .exceptions import InsufficientDataError, InvalidInputError, InvalidRateError


def as_real(name: str, value: Real) -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise InvalidInputError(f"{name} must be a real number; received {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise InvalidInputError(f"{name} must be finite.")
    return result


def positive(name: str, value: Real, *, allow_zero: bool = False) -> float:
    result = as_real(name, value)
    if result < 0 if allow_zero else result <= 0:
        relation = "non-negative" if allow_zero else "greater than zero"
        raise InvalidInputError(f"{name} must be {relation}.")
    return result


def rate(name: str, value: Real, *, lower_bound: float | None = None) -> float:
    result = as_real(name, value)
    if lower_bound is not None and result <= lower_bound:
        raise InvalidRateError(f"{name} must be greater than {lower_bound}.")
    return result


def positive_int(name: str, value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise InvalidInputError(f"{name} must be a positive integer.")
    return value


def finite_sequence(name: str, values: Iterable[Real], *, minimum_length: int = 1) -> tuple[float, ...]:
    try:
        result = tuple(as_real(f"{name}[{i}]", value) for i, value in enumerate(values))
    except TypeError as exc:
        raise InvalidInputError(f"{name} must be an iterable of real numbers.") from exc
    if len(result) < minimum_length:
        raise InsufficientDataError(f"{name} must contain at least {minimum_length} observation(s).")
    return result
