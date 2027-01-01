"""Config flow of Fibre France."""

from __future__ import annotations

import re
from typing import Any

import voluptuous as vol
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .client import ApiError, UnknownCommune, fetch_coverage
from .const import CONF_COMMUNE, DOMAIN

INSEE = re.compile(r"\d{5}|2[AB]\d{3}")


class FibreConfigFlow(ConfigFlow, domain=DOMAIN):
    """Asks for the town, and checks that it is known."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            code = user_input[CONF_COMMUNE].strip().upper()
            if not INSEE.fullmatch(code):
                errors[CONF_COMMUNE] = "invalid_commune"
            else:
                await self.async_set_unique_id(code)
                self._abort_if_unique_id_configured()
                try:
                    found = await fetch_coverage(async_get_clientsession(self.hass), code)
                except UnknownCommune:
                    errors[CONF_COMMUNE] = "unknown_commune"
                except ApiError:
                    errors["base"] = "cannot_connect"
                else:
                    return self.async_create_entry(title=found["name"], data={CONF_COMMUNE: code})
        schema = self.add_suggested_values_to_schema(vol.Schema({vol.Required(CONF_COMMUNE): str}), user_input)
        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)
