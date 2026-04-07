"""Custom exceptions for my_advanced_lib."""


class AdvancedLibError(Exception):
    """Base exception for the library."""


class RetryError(AdvancedLibError):
    """Raised when retry attempts are exhausted."""


class DataValidationError(AdvancedLibError):
    """Raised when input data fails validation checks."""


class AuthenticationError(AdvancedLibError):
    """Raised when auth checks fail."""


class ConfigurationError(AdvancedLibError):
    """Raised when configuration is invalid."""


class PluginRegistrationError(AdvancedLibError):
    """Raised when plugin registration fails."""


class SerializationError(AdvancedLibError):
    """Raised when serialization/deserialization fails."""
