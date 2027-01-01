"""Diagnostics: the figures, never the town."""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant

from .const import VERSION
from .coordinator import FibreConfigEntry


async def async_get_config_entry_diagnostics(hass: HomeAssistant, entry: FibreConfigEntry) -> dict[str, Any]:
    coordinator = entry.runtime_data
    error = coordinator.last_exception
    return {
        "version": VERSION,
        "last_update_success": coordinator.last_update_success,
        "last_error": type(error).__name__ if error else None,
        "data": {k: str(v) for k, v in (coordinator.data or {}).items() if k != "name"},
    }
