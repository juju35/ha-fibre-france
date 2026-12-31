"""Config flow for Fibre France."""

from __future__ import annotations

from typing import Any

import voluptuous as vol
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult

from .const import CONF_BAN_ID, CONF_COMMUNE, DOMAIN


class FibreConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle config flow for Fibre France."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        errors: dict[str, str] = {}
        if user_input is not None:
            commune = str(user_input.get(CONF_COMMUNE, "")).strip()
            ban_id = str(user_input.get(CONF_BAN_ID, "")).strip()
            if not commune and not ban_id:
                errors[CONF_COMMUNE] = "missing_location"
            else:
                key = ban_id or commune
                await self.async_set_unique_id(f"{DOMAIN}_{key}")
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title=f"Fibre {key}",
                    data={CONF_COMMUNE: commune, CONF_BAN_ID: ban_id},
                )

        schema = vol.Schema(
            {
                vol.Required(CONF_COMMUNE, default="35238"): str,
                vol.Optional(CONF_BAN_ID, default=""): str,
            }
        )
        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)
