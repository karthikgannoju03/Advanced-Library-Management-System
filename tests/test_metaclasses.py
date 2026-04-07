from __future__ import annotations

import pytest

from my_advanced_lib.core.metaclasses import PluginMount
from my_advanced_lib.exceptions import PluginRegistrationError


def test_plugin_registration_and_creation() -> None:
    class PluginBase(metaclass=PluginMount):
        abstract = True

    class GreetingPlugin(PluginBase):
        plugin_name = "greeting_plugin"

        def __init__(self, prefix: str):
            self.prefix = prefix

        def greet(self, name: str) -> str:
            return f"{self.prefix} {name}"

    plugin = PluginMount.create("greeting_plugin", prefix="Hello")
    assert plugin.greet("Ada") == "Hello Ada"


def test_unknown_plugin_raises() -> None:
    with pytest.raises(PluginRegistrationError):
        PluginMount.create("does_not_exist")


def test_duplicate_plugin_name_raises() -> None:
    class AnotherBase(metaclass=PluginMount):
        abstract = True

    class UniqueOne(AnotherBase):
        plugin_name = "dup_name_example"

    with pytest.raises(PluginRegistrationError):
        class UniqueTwo(AnotherBase):
            plugin_name = "dup_name_example"
