"""DataUpdateCoordinator for Fibre France."""

from __future__ import annotations

import logging
from datetime import timedelta
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .client import fetch_fibre_status
from .const import CONF_BAN_ID, CONF_COMMUNE, DOMAIN, UPDATE_INTERVAL_HOURS

_LOGGER = logging.getLogger(__name__)


class FibreCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Polls ARCEP fibre status."""

    def __init__(self, hass: HomeAssistant, config: dict[str, Any]) -> None:
        super().__init__(hass, _LOGGER, name=DOMAIN, update_interval=timedelta(hours=UPDATE_INTERVAL_HOURS))
        self.commune_code = str(config.get(CONF_COMMUNE, ""))
        self.ban_id = str(config.get(CONF_BAN_ID, ""))

    async def _async_update_data(self) -> dict[str, Any]:
        session = async_get_clientsession(self.hass)
        try:
            return await fetch_fibre_status(session, self.commune_code, self.ban_id)
        except Exception as err:
            raise UpdateFailed(f"Error fetching fibre status: {err}") from err
