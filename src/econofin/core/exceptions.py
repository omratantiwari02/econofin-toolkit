class FinKitError(Exception):
    """Base exception for Econofin errors."""


class InvalidInputError(FinKitError, ValueError):
    """Raised when an input violates a documented constraint."""


class InvalidRateError(InvalidInputError):
    """Raised when a rate is outside the mathematically valid domain."""


class InsufficientDataError(InvalidInputError):
    """Raised when the supplied observations cannot support a calculation."""


class ConvergenceError(FinKitError, ArithmeticError):
    """Raised when an iterative numerical method cannot find a solution."""


class MissingDependencyError(FinKitError, ImportError):
    """Raised when an optional dependency is needed but is not installed."""
