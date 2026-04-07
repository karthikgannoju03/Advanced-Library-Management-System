"""Metaclass-powered plugin registration system."""

from __future__ import annotations

from typing import Any

from my_advanced_lib.exceptions import PluginRegistrationError


class PluginMount(type):
    """Metaclass that auto-registers subclasses into a plugin registry."""

    registry: dict[str, type] = {}

    def __new__(mcls, name: str, bases: tuple[type, ...], namespace: dict[str, Any]):
        cls = super().__new__(mcls, name, bases, namespace)
        if not namespace.get("abstract", False):
            plugin_name = namespace.get("plugin_name", name.lower())
            if plugin_name in mcls.registry:
                raise PluginRegistrationError(f"Duplicate plugin name: {plugin_name}")
            mcls.registry[plugin_name] = cls
        return cls

    @classmethod
    def create(mcls, plugin_name: str, **kwargs: Any) -> Any:
        """Build a registered plugin instance by name."""
        plugin_cls = mcls.registry.get(plugin_name)
        if plugin_cls is None:
            raise PluginRegistrationError(f"Unknown plugin: {plugin_name}")
        return plugin_cls(**kwargs)
