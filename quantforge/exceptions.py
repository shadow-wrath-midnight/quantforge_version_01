"""Domain-specific exceptions."""


class QuantForgeError(Exception):
    """Base exception for expected QuantForge failures."""


class DataValidationError(QuantForgeError, ValueError):
    """Raised when input market data violates the data contract."""


class ConfigurationError(QuantForgeError, ValueError):
    """Raised when configuration values are invalid."""


class BacktestError(QuantForgeError):
    """Raised when a simulation cannot be completed safely."""
