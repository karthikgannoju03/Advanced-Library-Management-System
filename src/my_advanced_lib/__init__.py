"""Advanced Python library showcasing decorators, generators, context managers, and metaclasses."""

from .core.context_managers import managed_db_connection, temporary_config, temporary_workdir
from .core.decorators import Cache, authenticated, retry, timer, validate_input
from .core.generators import DataPipeline, batch_generator, fibonacci_generator
from .core.metaclasses import PluginMount
from .exceptions import (
    AdvancedLibError,
    AuthenticationError,
    ConfigurationError,
    DataValidationError,
    PluginRegistrationError,
    RetryError,
    SerializationError,
)
from .utils.serializers import deserialize_json, serialize_json
from .utils.validators import ensure_required_keys, is_positive_int

__all__ = [
    "AdvancedLibError",
    "AuthenticationError",
    "Cache",
    "ConfigurationError",
    "DataPipeline",
    "DataValidationError",
    "PluginMount",
    "PluginRegistrationError",
    "RetryError",
    "SerializationError",
    "authenticated",
    "batch_generator",
    "deserialize_json",
    "ensure_required_keys",
    "fibonacci_generator",
    "is_positive_int",
    "managed_db_connection",
    "retry",
    "serialize_json",
    "temporary_config",
    "temporary_workdir",
    "timer",
    "validate_input",
]
