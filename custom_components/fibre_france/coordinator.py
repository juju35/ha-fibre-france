"""DataUpdateCoordinator of Fibre France."""

from __future__ import annotations

import logging
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .client import ApiError, fetch_coverage
from .const import CONF_COMMUNE, DOMAIN

_LOGGER = logging.getLogger(__name__)

type FibreConfigEntry = ConfigEntry[FibreCoordinator]


class FibreCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Reads the fibre coverage of a town."""

    config_entry: FibreConfigEntry

    def __init__(self, hass: HomeAssistant, entry: FibreConfigEntry) -> None:
        super().__init__(hass, _LOGGER, config_entry=entry, name=DOMAIN, update_interval=timedelta(hours=24))

    async def _async_update_data(self) -> dict[str, Any]:
        try:
            return await fetch_coverage(async_get_clientsession(self.hass), self.config_entry.data[CONF_COMMUNE])
        except ApiError as err:
            raise UpdateFailed(str(err)) from err
