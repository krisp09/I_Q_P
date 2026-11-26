class QuantPlatformError(Exception):
    """Base exception for expected platform errors."""


class ConfigurationError(QuantPlatformError):
    """Raised when application configuration is invalid or incomplete."""


class DataValidationError(QuantPlatformError):
    """Raised when market or reference data fails validation."""


class RiskLimitError(QuantPlatformError):
    """Raised when a proposed paper trade violates a risk constraint."""


class UnsupportedExecutionModeError(QuantPlatformError):
    """Raised when an execution mode outside the approved scope is requested."""
